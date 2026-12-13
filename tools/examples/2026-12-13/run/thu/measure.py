# 목차 링크를 눌렀을 때 제목이 어디에 멈추는지, 스크롤이 한 번에 가는지 여러 단계로 가는지 Chromium에서 잰다
import asyncio
import shutil

from playwright.async_api import async_playwright

URL = "file:///work/reading-notes-toc/index.html"

SAMPLE_JS = """() => {
  window.__samples = [];
  const start = performance.now();
  const tick = () => {
    window.__samples.push([Math.round(performance.now() - start), Math.round(window.scrollY)]);
    if (performance.now() - start < 1500) requestAnimationFrame(tick);
  };
  document.querySelector('a[href="#ch2"]').click();
  requestAnimationFrame(tick);
}"""

STATE_JS = """() => {
  const target = document.getElementById('ch2');
  const header = document.querySelector('.site-header');
  return {
    scrollY: Math.round(window.scrollY),
    targetTop: Math.round(target.getBoundingClientRect().top),
    headerBottom: Math.round(header.getBoundingClientRect().bottom),
  };
}"""


def summarize(samples):
    values = [y for _, y in samples]
    distinct = sorted(set(values))
    settle = next(t for t, y in samples if y == values[-1])
    return {"frames": len(samples), "distinct_positions": len(distinct), "settled_at_ms": settle, "final": values[-1]}


async def click_case(page, css_name, label, shot=None):
    shutil.copyfile("css/" + css_name, "scroll.css")
    await page.goto(URL)
    await page.evaluate(SAMPLE_JS)
    await page.wait_for_timeout(1800)
    state = await page.evaluate(STATE_JS)
    samples = await page.evaluate("window.__samples")
    covered = state["targetTop"] < state["headerBottom"]
    print(f"[{label}] 제목 위치 {state['targetTop']}px, 헤더 아래 끝 {state['headerBottom']}px ->", "가려짐" if covered else "보임")
    print(f"    스크롤: {summarize(samples)}")
    if shot:
        await page.screenshot(path=shot)
    return samples


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 390, "height": 640})
        print("Chromium", browser.version)

        await click_case(page, "case0_none.css", "CSS 없음", "shot_case0.png")
        await click_case(page, "case1_margin.css", "scroll-margin-top: 5rem", "shot_case1.png")
        await click_case(page, "case2_padding.css", "scroll-padding-top: 5rem", "shot_case2.png")
        samples = await click_case(page, "case3_note.css", "노트의 CSS 전체", "shot_case3.png")
        print("    0.1초 간격 위치:", [y for t, y in samples if t % 100 < 17][:12])
        await click_case(page, "case4_smooth_only.css", "scroll-behavior: smooth 만")

        await page.emulate_media(reduced_motion="reduce")
        matches = await page.evaluate("matchMedia('(prefers-reduced-motion: no-preference)').matches")
        print("모션 줄이기 켬 -> no-preference 일치:", matches)
        await click_case(page, "case3_note.css", "노트의 CSS 전체 + 모션 줄이기")
        await page.emulate_media(reduced_motion="no-preference")

        shutil.copyfile("css/case1_margin.css", "scroll.css")
        await page.goto(URL + "#ch2")
        await page.wait_for_timeout(500)
        print("[주소에 #ch2를 붙여 열기]", await page.evaluate(STATE_JS))
        await page.goto(URL)
        await page.evaluate("document.getElementById('ch2').scrollIntoView()")
        await page.wait_for_timeout(500)
        print("[scrollIntoView()]", await page.evaluate(STATE_JS))
        print("[계산된 값]", await page.evaluate("getComputedStyle(document.getElementById('ch2')).scrollMarginTop"))
        await page.add_style_tag(content="html { font-size: 20px; }")
        print("[html 글자 크기 20px일 때]", await page.evaluate("getComputedStyle(document.getElementById('ch2')).scrollMarginTop"))

        for label, first_rule in [(":where 사용", ".prose :where(h2, h3, h4) { scroll-margin-top: 5rem; }"), (":where 없이", ".prose h2 { scroll-margin-top: 5rem; }")]:
            open("scroll.css", "w", encoding="utf-8").write(first_rule + "\n.chapter { scroll-margin-top: 2rem; }\n")
            await page.goto(URL)
            value = await page.evaluate("getComputedStyle(document.getElementById('ch2')).scrollMarginTop")
            print(f"[{label} + 뒤에 .chapter 2rem] 계산된 값:", value)
        shutil.copyfile("css/case3_note.css", "scroll.css")
        await browser.close()


asyncio.run(main())
