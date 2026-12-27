"""제목에 실제로 쓰인 글꼴을 세 가지 CSS에서 읽는다 (Chromium이 알려 주는 값)."""
import asyncio
from pathlib import Path

from playwright.async_api import async_playwright

PAGES = [
    (":root에 값이 있고 자기 이름으로 연결", "dist/f1_root.html"),
    ("값은 다른 이름에 있는데 자기 이름으로 연결", "dist/f2_self.html"),
    ("값이 있는 원본 변수로 연결", "dist/f3_source.html"),
]


async def used_fonts(page, selector: str) -> str:
    """요소의 글자를 그리는 데 실제로 쓰인 글꼴 이름을 Chromium에 묻는다."""
    cdp = await page.context.new_cdp_session(page)
    await cdp.send("DOM.enable")
    await cdp.send("CSS.enable")
    root = await cdp.send("DOM.getDocument")
    node = await cdp.send("DOM.querySelector", {"nodeId": root["root"]["nodeId"], "selector": selector})
    fonts = await cdp.send("CSS.getPlatformFontsForNode", {"nodeId": node["nodeId"]})
    return ", ".join(f["familyName"] for f in fonts["fonts"])


async def main() -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        print("Chromium", browser.version)
        for label, path in PAGES:
            page = await browser.new_page(viewport={"width": 520, "height": 150})
            await page.goto(Path(path).resolve().as_uri())
            value = await page.locator("h1").evaluate("e => getComputedStyle(e).getPropertyValue('--font-sans').trim()")
            family = await page.locator("h1").evaluate("e => getComputedStyle(e).fontFamily")
            print(f"[{label}]")
            print(f"  제목에서 본 --font-sans 값: {value or '(값 없음)'}")
            print(f"  계산된 font-family의 맨 앞: {family.split(',')[0]}")
            print(f"  실제로 쓰인 글꼴: {await used_fonts(page, 'h1')}")
            await page.screenshot(path=f"dist/shot_{Path(path).stem}.png")
            await page.close()
        await browser.close()


asyncio.run(main())
