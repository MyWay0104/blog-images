# marked가 만든 HTML을 Chromium 375px 폭으로 열어 글자 크기와 가로 넘침을 잰다
import asyncio
import subprocess

from playwright.async_api import async_playwright

PAGE = """<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"></head><body>{body}</body></html>"""


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 375, "height": 420})
        for name in ["note_stuck", "note_blank"]:
            text = open(name + ".md", encoding="utf-8").read()
            body = subprocess.run(["marked"], input=text, capture_output=True, text=True, check=True).stdout
            open(name + ".html", "w", encoding="utf-8").write(PAGE.format(body=body))
            await page.goto("file:///work/reading-notes-md/" + name + ".html")
            info = await page.evaluate(
                """() => {
                  const first = document.body.firstElementChild;
                  const style = getComputedStyle(first);
                  return {
                    tag: first.tagName,
                    fontSize: style.fontSize,
                    fontWeight: style.fontWeight,
                    height: Math.round(first.getBoundingClientRect().height),
                    scrollWidth: document.documentElement.scrollWidth,
                    clientWidth: document.documentElement.clientWidth,
                  };
                }"""
            )
            print(name, info)
            await page.screenshot(path=name + "_375.png")
        await browser.close()


asyncio.run(main())
