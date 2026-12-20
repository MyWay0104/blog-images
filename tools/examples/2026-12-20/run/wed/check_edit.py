"""book.svg에서 to 값 하나만 바꾼 파일을 그려, 달라지는 곳이 책갈피뿐인지 본다."""
import asyncio
import os

from PIL import Image, ImageChops
from playwright.async_api import async_playwright


async def shot(page, name: str, out: str) -> int:
    await page.goto("file://" + os.path.abspath(name))
    top = await page.evaluate(
        """() => { const s = document.documentElement; s.pauseAnimations(); s.setCurrentTime(2);
        return Math.round(document.querySelector('#g-bookmark path').getBoundingClientRect().top); }"""
    )
    await page.screenshot(path=out)
    return top


async def main() -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 800, "height": 520})
        a = await shot(page, "book.svg", "edit_a.png")
        b = await shot(page, "book_to30.svg", "edit_b.png")
        await browser.close()
    print(f'to="0 70": 2초에 책갈피 위쪽 끝 y = {a}px')
    print(f'to="0 30": 2초에 책갈피 위쪽 끝 y = {b}px')
    box = ImageChops.difference(Image.open("edit_a.png").convert("RGB"), Image.open("edit_b.png").convert("RGB")).getbbox()
    print("두 화면에서 달라진 영역 (왼쪽, 위, 오른쪽, 아래):", box)


asyncio.run(main())
