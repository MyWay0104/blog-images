"""세 가지 CSS로 만든 같은 카드를 Chromium으로 열어, 실제로 적용된 값을 적는다."""
import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

PAGES = [
    ("기존", "dist/before.html"),
    ("통째로 덮어씀", "dist/overwritten.html"),
    ("색 토큰만 병합", "dist/merged.html"),
]
PROBES = [
    ("버튼 배경색", "button", "backgroundColor"),
    ("카드 모서리", "article", "borderRadius"),
    ("본문 줄 간격", ".note-body", "lineHeight"),
    ("인용문 왼쪽 선", "blockquote", "borderLeftWidth"),
    ("소제목 이동 여백", "h3", "scrollMarginTop"),
    ("글꼴", "body", "fontFamily"),
]


async def main() -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        print("Chromium", browser.version)
        for label, path in PAGES:
            page = await browser.new_page(viewport={"width": 560, "height": 330})
            await page.goto(Path(path).resolve().as_uri())
            print(f"[{label}] {path}")
            for name, selector, prop in PROBES:
                value = await page.locator(selector).first.evaluate(f"e => getComputedStyle(e).{prop}")
                if prop == "fontFamily":
                    value = value.split(",")[0] + " (맨 앞의 글꼴 이름)"
                print(f"  {name}: {value}")
            await page.screenshot(path=f"dist/shot_{Path(path).stem}.png")
            await page.close()
        await browser.close()


asyncio.run(main())
