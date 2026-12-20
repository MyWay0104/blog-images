"""직접 쓴 book.svg를 Chromium으로 그려 0초와 2초의 화면을 찍는다."""
import asyncio
import os

from playwright.async_api import async_playwright


async def main() -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        print("Chromium", browser.version)
        page = await browser.new_page(viewport={"width": 800, "height": 520})
        await page.goto("file://" + os.path.abspath("book.svg"))
        for sec in (0, 1, 2):
            pos = await page.evaluate(
                """(sec) => { const s = document.documentElement; s.pauseAnimations(); s.setCurrentTime(sec);
                const b = document.querySelector('#g-bookmark path').getBoundingClientRect();
                return Math.round(b.top); }""",
                sec,
            )
            await page.screenshot(path=f"book_{sec}s.png")
            print(f"{sec}초: 책갈피 위쪽 끝 y = {pos}px")
        counts = await page.evaluate(
            """() => ({path: document.querySelectorAll('path').length, gradient: document.querySelectorAll('linearGradient').length,
            group: document.querySelectorAll('g').length, animate: document.querySelectorAll('animateTransform').length, text: document.querySelectorAll('text').length})"""
        )
        print("요소 개수", counts)
        await browser.close()


asyncio.run(main())
