# 원고 HTML 미리보기: python3 pv.py <html> <out.png> <시작비율 0~1> [높이]
import sys,asyncio,os
from playwright.async_api import async_playwright
async def main(src,out,frac,h):
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':820,'height':h})
        await pg.goto('file://'+os.path.abspath(src)); await pg.wait_for_timeout(500)
        # 로컬 미리보기에서는 이미지 자리 상자가 보인다(주소 참조 버전은 네트워크가 없어 깨져 보임)
        total=await pg.evaluate('document.documentElement.scrollHeight')
        y=int(total*frac); await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=out); print('total',total,'y',y)
        await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 1500))
