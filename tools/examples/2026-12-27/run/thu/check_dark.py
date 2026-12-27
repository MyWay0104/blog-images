"""같은 버튼 두 개(바깥, .dark 안)의 실제 배경색을 세 가지 CSS에서 읽는다."""
import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

PAGES = [
    ("연결 없음", "dist/1_none.html"),
    ("@theme", "dist/2_theme.html"),
    ("@theme inline", "dist/3_inline.html"),
]


async def main() -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        print("Chromium", browser.version)
        for label, path in PAGES:
            page = await browser.new_page(viewport={"width": 420, "height": 170})
            await page.goto(Path(path).resolve().as_uri())
            outside = await page.locator("#outside").evaluate("e => getComputedStyle(e).backgroundColor")
            inside = await page.locator("#inside").evaluate("e => getComputedStyle(e).backgroundColor")
            print(f"[{label}]")
            print(f"  바깥의 버튼:     {outside}")
            print(f"  .dark 안의 버튼: {inside}")
            await page.screenshot(path=f"dist/shot_{Path(path).stem}.png")
            # 이번에는 .dark 를 문서 맨 위(html)에 붙이고 바깥의 버튼을 다시 읽는다
            await page.evaluate("document.documentElement.classList.add('dark')")
            top = await page.locator("#outside").evaluate("e => getComputedStyle(e).backgroundColor")
            print(f"  html에 .dark를 붙인 뒤 바깥의 버튼: {top}")
            await page.close()
        await browser.close()


asyncio.run(main())
