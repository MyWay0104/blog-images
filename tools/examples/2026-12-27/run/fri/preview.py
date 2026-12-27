"""테마 색으로 작은 화면 조각을 브라우저에 그려 그림으로 저장하고, 브라우저가 계산한 색으로 명암비를 다시 계산한다."""
import asyncio
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

from playwright.async_api import Page, async_playwright
from pydantic import BaseModel

from contrast import contrast, passes, show
from suggest import darken

OUT = Path("dist")
STYLE = """
body { margin: 0; font-family: "Noto Sans CJK KR", sans-serif; font-size: 14px; }
.cell { width: 310px; height: 72px; display: flex; align-items: center; justify-content: center;
        background: var(--background); color: var(--foreground); }
.btn { border: 0; border-radius: 6px; padding: 9px 18px; font: inherit; font-weight: 500; }
.primary { background: var(--primary); color: var(--primary-foreground); }
.destructive { background: var(--destructive); color: var(--destructive-foreground); }
.muted { background: var(--muted); color: var(--muted-foreground); padding: 9px 18px; border-radius: 6px; }
.card { background: var(--card); padding: 9px 18px; border-radius: 6px; border: 1px solid var(--border); }
.hint { color: var(--muted-foreground); }
.danger { color: var(--destructive); }
.input { width: 150px; height: 36px; box-sizing: border-box; border: 1px solid var(--input);
         border-radius: 6px; background: transparent; }
.gray { width: 310px; height: 56px; display: flex; align-items: center; padding-left: 16px;
        box-sizing: border-box; background: #ffffff; font-size: 16px; }
.cand { width: 120px; height: 64px; display: flex; align-items: center; justify-content: center; background: var(--background); }
"""


class Sample(BaseModel):
    """화면 조각 하나. fg와 bg는 (CSS 선택자, 읽을 속성)이다."""

    key: str
    label: str
    html: str
    fg: tuple[str, str]
    bg: tuple[str, str]
    threshold: Decimal = Decimal("4.5")


SAMPLES = [
    Sample(key="primary", label="Primary 버튼", html='<button class="btn primary">다시 읽기</button>',
           fg=(".btn", "color"), bg=(".btn", "background-color")),
    Sample(key="muted", label="Muted 영역의 글자", html='<div class="muted">3일 전에 읽음</div>',
           fg=(".muted", "color"), bg=(".muted", "background-color")),
    Sample(key="hint", label="카드 위의 흐린 글자", html='<div class="card"><span class="hint">3일 전에 읽음</span></div>',
           fg=(".hint", "color"), bg=(".card", "background-color")),
    Sample(key="destructive", label="위험 버튼", html='<button class="btn destructive">노트 삭제</button>',
           fg=(".btn", "color"), bg=(".btn", "background-color")),
    Sample(key="danger", label="바탕 위의 위험 색 글자", html='<span class="danger">노트 삭제</span>',
           fg=(".danger", "color"), bg=(".cell", "background-color")),
    Sample(key="input", label="바탕 위의 입력창 경계", html='<input class="input" aria-label="책 제목">',
           fg=(".input", "border-top-color"), bg=(".cell", "background-color"), threshold=Decimal("3")),
]


def to_hex(css_color: str) -> str:
    """브라우저가 돌려준 'rgb(166, 124, 82)' 꼴을 #a67c52 꼴로 바꾼다."""
    r, g, b = (int(v) for v in re.findall(r"\d+", css_color)[:3])
    return f"#{r:02x}{g:02x}{b:02x}"


def variables(tokens: dict[str, str]) -> str:
    return " ".join(f"--{name}: {value};" for name, value in tokens.items())


async def computed(page: Page, selector: str, prop: str) -> str:
    value = await page.locator(selector).first.evaluate("(e, p) => getComputedStyle(e).getPropertyValue(p)", prop)
    return to_hex(value)


async def draw(page: Page, root_vars: str, body: str) -> None:
    await page.set_content(f"<!doctype html><html lang='ko'><head><meta charset='utf-8'><style>:root {{ {root_vars} }}{STYLE}</style></head><body>{body}</body></html>")


async def main(json_path: str) -> None:
    data = json.loads(Path(json_path).read_text(encoding="utf-8"))
    OUT.mkdir(exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        print("Chromium", browser.version)
        # 화면 조각은 1.5배 배율로 그린다. 글자와 색의 지정값은 그대로이고 그림의 점 수만 늘어난다
        page = await browser.new_page(viewport={"width": 700, "height": 200}, device_scale_factor=1.5)
        # 1) 테마의 여섯 조합을 라이트와 다크로 그린다
        for mode in ("light", "dark"):
            print(f"[{mode}] 브라우저가 계산한 색으로 다시 계산")
            for sample in SAMPLES:
                await draw(page, variables(data[mode]), f'<div class="cell">{sample.html}</div>')
                fg = await computed(page, *sample.fg)
                bg = await computed(page, *sample.bg)
                ratio = contrast(bg, fg)
                verdict = "통과" if passes(ratio, sample.threshold) else "미달"
                print(f"  {sample.label}: {fg} / {bg} -> {show(ratio)}  기준 {sample.threshold}  {verdict}")
                await page.locator(".cell").screenshot(path=str(OUT / f"{mode}_{sample.key}.png"))
        # 2) Primary 버튼의 바탕색 후보
        light = data["light"]
        for percent in (0, 10, 11, 14, 17):
            tokens = dict(light, primary=darken(light["primary"], percent))
            await draw(page, variables(tokens), '<div class="cand"><button class="btn primary">다시 읽기</button></div>')
            await page.locator(".cand").screenshot(path=str(OUT / f"cand_{percent:02d}.png"))
        # 3) 흰 바탕 위의 회색 글자 세 가지는 2배 배율로 그린다
        page2 = await browser.new_page(viewport={"width": 700, "height": 200}, device_scale_factor=2)
        for gray in ("#767676", "#76767f", "#777777"):
            await draw(page2, "", f'<div class="gray" style="color: {gray}">오늘 읽은 문장을 옮겨 적었습니다</div>')
            await page2.locator(".gray").screenshot(path=str(OUT / f"gray_{gray[1:]}.png"))
        await browser.close()
    print(f"그림 {len(list(OUT.glob('*.png')))}장을 {OUT}/ 에 저장")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("사용법: python preview.py <테마 json>")
    asyncio.run(main(sys.argv[1]))
