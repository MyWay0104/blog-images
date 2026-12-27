# 수요일(12/30) 글 "tweakcn 사용법"의 도식 HTML을 만든다: r_02, r_07, r_11, r_13, r_15, r_16 (그림으로 바꾸는 일은 mk_wed9_dia.sh)
# r_13은 /work/reading-notes-theme 에서 Chromium이 실제로 그린 화면 세 장(r_shot_*.png)을 넣는다
HEAD = '<html><head><meta charset="utf-8"><link rel="stylesheet" href="dia.css"><style>:root{--bg:#0b1026;--fg:#edf2ff;--ac:#748ffc}\n'
BASE = '''.b{border-radius:20px;padding:20px 22px;background:#141b3d;border:3px solid #2f3f8f;min-width:0}
.b.hot{border-color:var(--ac)}
.t{font-size:26px;font-weight:900;color:#fff}
.d{font-size:18.5px;color:#dbe4ff;line-height:1.5;margin-top:8px;word-break:keep-all}
.d b{color:#fff}
.s{font-size:17px;font-weight:700;color:#91a7ff;letter-spacing:.5px}
.foot{margin-top:22px;font-size:16.5px;color:#91a7ff;text-align:center;line-height:1.5;word-break:keep-all}
.ar{display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:900;color:var(--ac)}
code{font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:.9em;color:#bac8ff}
'''
def page(name, css, body):
    open(name + '.html', 'w', encoding='utf-8').write(HEAD + BASE + css + '</style></head><body><div id="card">\n' + body + '\n</div></body></html>')

# 02: 한눈에
page('r_02', '''.row{display:grid;grid-template-columns:1fr 50px 1fr 50px 1fr;align-items:stretch}
.n{display:inline-block;font-size:16px;font-weight:700;color:#0b1026;background:#91a7ff;border-radius:999px;padding:2px 13px;margin-bottom:10px}''',
'''<div class="k">tweakcn은 테마를 고르는 곳, 결과물은 CSS 코드</div><h1>고르고, 내보내고, 내 CSS에 넣는다</h1>
<div class="row">
<div class="b"><div class="n">1 · 고르기</div><div class="t">테마 편집기</div><div class="d">미리 만들어진 테마를 고르거나 색, 모서리, 글꼴을 <b>화면을 보며</b> 바꾼다</div></div>
<div class="ar">→</div>
<div class="b hot"><div class="n">2 · 내보내기</div><div class="t">Code 창</div><div class="d"><b>CSS 변수 묶음</b>이 나온다. <code>:root</code>와 <code>.dark</code>에 색 값이 들어 있다</div></div>
<div class="ar">→</div>
<div class="b"><div class="n">3 · 넣기</div><div class="t">내 프로젝트의 CSS</div><div class="d">명령 한 줄로 받거나, 복사해서 <b>색 토큰만</b> 옮긴다</div></div>
</div>
<div class="foot">tweakcn.com의 설명과 편집기 화면을 직접 확인해 옮긴 것 (2026-12-27)</div>''')

# 07: 내보낸 코드의 여섯 덩어리
page('r_07', '''.li{display:grid;grid-template-columns:310px 1fr;gap:14px;align-items:stretch;margin-bottom:11px}
.c{border-radius:16px;padding:14px 18px;background:#0f1533;border:3px solid #2f3f8f;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:19px;color:#bac8ff;display:flex;align-items:center}
.c.hot{border-color:var(--ac);color:#fff}
.x{border-radius:16px;padding:12px 18px;background:#141b3d;border:3px solid #2f3f8f;font-size:18.5px;color:#dbe4ff;line-height:1.45;word-break:keep-all}
.x b{color:#fff}''',
'''<div class="k">Code 창에서 받은 CSS 173줄</div><h1>내보낸 코드는 여섯 덩어리다</h1>
<div class="li"><div class="c">@import "tailwindcss";</div><div class="x">Tailwind CSS를 불러온다. <b>이미 내 파일에 있는 줄</b>이다</div></div>
<div class="li"><div class="c">@custom-variant dark (...)</div><div class="x"><code>.dark</code> 클래스가 붙었을 때를 다크 모드로 삼는다</div></div>
<div class="li"><div class="c hot">:root { --primary: ...; }</div><div class="x"><b>라이트 모드의 실제 값.</b> 색 32개와 글꼴, 모서리, 그림자가 들어 있다</div></div>
<div class="li"><div class="c hot">.dark { --primary: ...; }</div><div class="x"><b>다크 모드의 실제 값.</b> 같은 이름에 다른 색을 준다</div></div>
<div class="li"><div class="c">@theme inline { ... }</div><div class="x">변수를 Tailwind의 클래스 이름과 잇는다. <code>--primary</code>가 <code>bg-primary</code>가 된다</div></div>
<div class="li"><div class="c">@layer base { ... }</div><div class="x">테두리 색과 <code>body</code>의 배경색, 글자색을 기본으로 정한다</div></div>
<div class="foot">테마의 색은 굵은 테두리의 두 덩어리(<code>:root</code>, <code>.dark</code>)에 있다. Vintage Paper 테마를 Tailwind v4, oklch로 내보낸 코드 기준</div>''')

# 11: 가져오는 방법 두 가지
page('r_11', '''.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cmd{margin-top:12px;border-radius:12px;padding:10px 14px;background:#0f1533;border:2px solid #2f3f8f;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:16.5px;color:#bac8ff;word-break:break-all;line-height:1.45}
.kv{margin-top:12px;font-size:18.5px;line-height:1.5;color:#dbe4ff;word-break:keep-all}
.kv i{font-style:normal;display:block;font-size:15.5px;font-weight:700;color:#91a7ff;margin-top:10px}
.kv b{color:#fff}''',
'''<div class="k">Code 창이 주는 두 가지 길</div><h1>명령 한 줄이냐, 복사해서 옮기느냐</h1>
<div class="two">
<div class="b"><div class="s">방법 1</div><div class="t">명령으로 받기</div><div class="cmd">npx shadcn@latest add https://tweakcn.com/r/themes/vintage-paper.json</div><div class="kv"><i>맞는 경우</i><b>새 프로젝트.</b> 지킬 것이 아직 없을 때<i>알아 둘 것</i>shadcn CLI의 <code>add</code>는 이름 대신 URL도 받는다. <code>--dry-run</code>, <code>--diff</code>로 미리 볼 수 있다</div></div>
<div class="b hot"><div class="s">방법 2</div><div class="t">복사해서 옮기기</div><div class="cmd">Code 창의 Copy → 내 globals.css와 비교 → 색 토큰만 옮긴다</div><div class="kv"><i>맞는 경우</i><b>이미 만든 프로젝트.</b> 전용 CSS가 쌓여 있을 때<i>알아 둘 것</i>통째로 붙여 넣으면 내 파일에만 있던 규칙이 사라진다</div></div>
</div>
<div class="foot">어느 쪽이 더 정식인가가 아니라, 지금 파일을 얼마나 보존해야 하는가로 고른다. 방법 1의 명령은 이 글에서 실행하지 않았다</div>''')

# 13: 브라우저가 실제로 그린 세 화면
page('r_13', '''.rw{display:grid;grid-template-columns:330px 560px;gap:22px;align-items:center;margin-bottom:16px;justify-content:center}
.lb{border-radius:18px;padding:18px 20px;background:#141b3d;border:3px solid #2f3f8f}
.lb.hot{border-color:var(--ac)}
.lb .t{font-size:25px}
.lb .d{font-size:17.5px}
img{display:block;width:560px;height:290px;object-fit:cover;object-position:top;border-radius:14px;border:3px solid #2f3f8f}''',
'''<div class="k">같은 카드, CSS만 세 가지</div><h1>통째로 덮어쓴 것과 색만 옮긴 것</h1>
<div class="rw"><div class="lb"><div class="s">1 · 기존</div><div class="t">원래의 globals.css</div><div class="d">무채색 기본 테마. 모서리 10px, 인용문 왼쪽에 선이 있다</div></div><img src="r_shot_before.png"></div>
<div class="rw"><div class="lb"><div class="s">2 · 통째로 덮어씀</div><div class="t">내보낸 CSS를 그대로</div><div class="d">색은 바뀌었다. 그런데 <b>모서리가 4px</b>가 되고 <b>인용문의 선과 줄 간격</b>이 사라졌다</div></div><img src="r_shot_overwritten.png"></div>
<div class="rw"><div class="lb hot"><div class="s">3 · 색 토큰만 병합</div><div class="t">색 값만 옮김</div><div class="d"><b>색만 바뀌었다.</b> 모서리, 인용문의 선, 줄 간격은 그대로다</div></div><img src="r_shot_merged.png"></div>
<div class="foot">오른쪽 세 장은 Chromium 158이 실제로 그린 화면이다 (Tailwind CSS 4.3.3으로 컴파일, 2026-12-27). 테마는 tweakcn의 Vintage Paper</div>''')

# 15: 덮어쓰면 달라지는 것
page('r_15', '''.tb{display:grid;grid-template-columns:1.1fr 1fr 1fr 1fr;gap:9px}
.hd{font-size:18px;font-weight:700;color:#91a7ff;text-align:center;padding:4px 0}
.c{border-radius:14px;padding:12px 14px;background:#141b3d;border:3px solid #2f3f8f;font-size:18px;color:#dbe4ff;text-align:center;display:flex;align-items:center;justify-content:center;word-break:keep-all;line-height:1.35}
.c.n{justify-content:flex-start;text-align:left;font-weight:700;color:#fff}
.c.bad{border-color:#ff8787;color:#ffc9c9}
.c.ok{border-color:#69db7c;color:#d3f9d8}''',
'''<div class="k">Chromium에서 읽은 실제 적용값</div><h1>덮어쓰면 색 말고도 바뀐다</h1>
<div class="tb">
<div></div><div class="hd">기존</div><div class="hd">통째로 덮어씀</div><div class="hd">색 토큰만 병합</div>
<div class="c n">버튼 배경색</div><div class="c">무채색 (0.205)</div><div class="c ok">갈색 (0.618)</div><div class="c ok">갈색 (0.618)</div>
<div class="c n">카드 모서리</div><div class="c">10px</div><div class="c bad">4px</div><div class="c ok">10px</div>
<div class="c n">본문 줄 간격</div><div class="c">30.4px</div><div class="c bad">24px</div><div class="c ok">30.4px</div>
<div class="c n">인용문 왼쪽 선</div><div class="c">4px</div><div class="c bad">0px</div><div class="c ok">4px</div>
<div class="c n">소제목 이동 여백</div><div class="c">80px</div><div class="c bad">0px</div><div class="c ok">80px</div>
<div class="c n">맨 앞의 글꼴</div><div class="c">-apple-system</div><div class="c bad">Libre Baskerville</div><div class="c ok">-apple-system</div>
</div>
<div class="foot">초록은 바라던 결과, 빨강은 바라지 않았는데 바뀐 것. check_theme.py가 getComputedStyle로 읽은 값이다. 버튼 배경색은 oklch의 첫 숫자(밝기)만 적었다</div>''')

# 16: 정리
page('r_16', '''.li{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;border-radius:18px;padding:15px 20px;background:#141b3d;border:3px solid #2f3f8f;margin-bottom:12px}
.n{width:56px;height:56px;border-radius:50%;background:var(--ac);color:#0b1026;font-size:28px;font-weight:900;display:flex;align-items:center;justify-content:center}
.x{font-size:21.5px;font-weight:700;color:#fff;line-height:1.45;word-break:keep-all}
.x span{color:#91a7ff;font-weight:500}''',
'''<div class="k">정리</div><h1>tweakcn 테마를 가져올 때</h1>
<div class="li"><div class="n">1</div><div class="x">tweakcn은 테마를 고르는 편집기다. <span>결과물은 CSS 변수 묶음</span></div></div>
<div class="li"><div class="n">2</div><div class="x">테마의 색은 <code>:root</code>와 <code>.dark</code>에 있다. <span>패키지 안이 아니라 내 CSS 파일에 들어간다</span></div></div>
<div class="li"><div class="n">3</div><div class="x">새 프로젝트면 명령 한 줄. <span>npx shadcn@latest add 테마 주소</span></div></div>
<div class="li"><div class="n">4</div><div class="x">이미 만든 프로젝트면 색 토큰만 옮긴다. <span>통째로 덮어쓰면 내 규칙이 사라진다</span></div></div>
<div class="li"><div class="n">5</div><div class="x">바꾼 뒤에는 브라우저에서 값을 확인한다. <span>라이트, 다크, 좁은 화면 모두</span></div></div>''')
print('ok')
