"""oklch로 적힌 테마 색을 브라우저가 실제로 무슨 색으로 칠하는지 읽어, hex로 내보낸 값과 견준다."""
import asyncio
import json
import re
import sys
from pathlib import Path

from playwright.async_api import async_playwright

TOKEN = re.compile(r"--([a-z0-9-]+):\s*(oklch\([^)]*\));")
# 1x1 캔버스에 색을 칠하고 그 점의 R, G, B 값을 읽는다. 캔버스의 기본 색 공간은 sRGB다
PAINT = """color => {
  const ctx = document.createElement('canvas').getContext('2d');
  ctx.fillStyle = color;
  ctx.fillRect(0, 0, 1, 1);
  const [r, g, b] = ctx.getImageData(0, 0, 1, 1).data;
  return '#' + [r, g, b].map(v => v.toString(16).padStart(2, '0')).join('');
}"""


def block(css: str, selector: str) -> dict[str, str]:
    """선택자 블록 하나에서 '토큰 이름: oklch 값'을 뽑는다."""
    start = css.index(selector + " {")
    body = css[start : css.index("\n}", start)]
    return dict(TOKEN.findall(body))


async def main(css_path: str, json_path: str) -> None:
    css = Path(css_path).read_text(encoding="utf-8")
    exported = json.loads(Path(json_path).read_text(encoding="utf-8"))
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        print("Chromium", browser.version)
        page = await browser.new_page()
        for mode, selector in (("light", ":root"), ("dark", ".dark")):
            tokens = block(css, selector)
            same, different = 0, []
            for name, hex_value in exported[mode].items():
                painted = await page.evaluate(PAINT, tokens[name])
                if painted == hex_value:
                    same += 1
                else:
                    different.append(f"{name}: {tokens[name]} -> 칠한 색 {painted}, 내보낸 값 {hex_value}")
            print(f"[{mode}] 칠한 색이 내보낸 hex와 같은 토큰: {same}/{len(exported[mode])}")
            for line in different:
                print("  다름 ", line)
        primary = block(css, ":root")["primary"]
        print(f"예: --primary: {primary} -> {await page.evaluate(PAINT, primary)}")
        await browser.close()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("사용법: python check_oklch.py <테마 css> <테마 json>")
    asyncio.run(main(sys.argv[1], sys.argv[2]))
