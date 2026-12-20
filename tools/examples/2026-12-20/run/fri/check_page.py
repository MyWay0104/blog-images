"""만든 페이지 네 개를 Chromium으로 열어 버튼을 한 번 누르고, 누르기 전과 뒤의 글자를 적는다."""
import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

PAGES = [
    ("React가 만든 HTML만", "dist/1_react_only.html"),
    ("Tailwind CSS를 더한 것", "dist/2_with_css.html"),
    ("hydrateRoot로 동작을 연결한 것", "dist/3_hydrated.html"),
    ("React 없이 JavaScript로 만든 것", "vanilla.html"),
]


async def main() -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        print("Chromium", browser.version)
        for label, path in PAGES:
            page = await browser.new_page(viewport={"width": 520, "height": 300})
            errors: list[str] = []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            await page.goto(Path(path).resolve().as_uri())
            button = page.locator("button")
            before = await button.inner_text()
            radius = await page.locator("article").evaluate("e => getComputedStyle(e).borderRadius")
            await page.screenshot(path=f"dist/shot_{Path(path).stem}.png")
            await button.click()
            after = await button.inner_text()
            await page.screenshot(path=f"dist/shot_{Path(path).stem}_after.png")
            print(f"{label}: 카드 모서리 {radius}, 누르기 전 '{before}' -> 누른 뒤 '{after}', 콘솔 오류 {len(errors)}건")
            await page.close()
        await browser.close()


asyncio.run(main())
