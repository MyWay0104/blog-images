# 같은 index.html을 두 가지 주소로 열어 화면과 콘솔 메시지를 기록한다 (Chromium, Playwright)
import asyncio, os, json
from playwright.async_api import async_playwright
BASE = '/work/reading-notes'
TARGETS = [('file', 'file://' + BASE + '/index.html'), ('http', 'http://localhost:8000/index.html')]
async def main():
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        print('chromium', b.version)
        for name, url in TARGETS:
            pg = await b.new_page(viewport={'width': 460, 'height': 150}, device_scale_factor=2)
            msgs = []
            pg.on('console', lambda m, msgs=msgs: msgs.append(m.type + ': ' + m.text))
            pg.on('pageerror', lambda e, msgs=msgs: msgs.append('pageerror: ' + str(e)))
            await pg.goto(url); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'render_{name}.png')
            items = await pg.eval_on_selector_all('#list li', 'els => els.map(e => e.textContent)')
            origin = await pg.evaluate('location.origin'); proto = await pg.evaluate('location.protocol')
            out[name] = {'url': url, 'protocol': proto, 'origin': origin, 'items': items, 'console': msgs}
            await pg.close()
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=2))
asyncio.run(main())
