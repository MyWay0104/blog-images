# 목요일(12/31) 글 "@theme inline이란"의 도식 HTML을 만든다: s_02, s_06, s_09, s_11, s_15, s_16, s_17 (그림으로 바꾸는 일은 mk_thu9_dia.sh)
# s_11, s_15는 /work/reading-notes-theme-inline 에서 Chromium이 실제로 그린 화면(s_shot_*.png)을 넣는다
HEAD = '<html><head><meta charset="utf-8"><link rel="stylesheet" href="dia.css"><style>:root{--bg:#0f1a05;--fg:#f4fce3;--ac:#a9e34b}\n'
BASE = '''.b{border-radius:20px;padding:20px 22px;background:#1b2b0c;border:3px solid #4a6b1c;min-width:0}
.b.hot{border-color:var(--ac)}
.t{font-size:26px;font-weight:900;color:#fff}
.d{font-size:18.5px;color:#e9fac8;line-height:1.5;margin-top:8px;word-break:keep-all}
.d b{color:#fff}
.s{font-size:17px;font-weight:700;color:#c0eb75;letter-spacing:.5px}
.foot{margin-top:22px;font-size:16.5px;color:#c0eb75;text-align:center;line-height:1.5;word-break:keep-all}
code,.m{font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace}
code{font-size:.9em;color:#d8f5a2}
.cd{border-radius:14px;padding:12px 16px;background:#132008;border:2px solid #4a6b1c;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:17.5px;color:#d8f5a2;line-height:1.5;word-break:break-all}
.cd b{color:#fff;font-weight:700}.cd i{font-style:normal;color:#8aa860}
'''
def page(name, css, body):
    open(name + '.html', 'w', encoding='utf-8').write(HEAD + BASE + css + '</style></head><body><div id="card">\n' + body + '\n</div></body></html>')

# 02: 한눈에
page('s_02', '''.fl{display:grid;grid-template-columns:1fr;gap:0}
.st{display:grid;grid-template-columns:230px 1fr;gap:16px;align-items:center}
.lb{font-size:20px;font-weight:900;color:#fff}.lb span{display:block;font-size:15.5px;font-weight:700;color:#c0eb75;margin-bottom:4px}
.dn{text-align:center;font-size:30px;font-weight:900;color:var(--ac);line-height:1;padding:8px 0 8px 246px}
.cd.hot{border-color:var(--ac);border-width:3px}''',
'''<div class="k">@theme inline은 번역표다</div><h1>--primary가 bg-primary가 되는 길</h1>
<div class="fl">
<div class="st"><div class="lb"><span>1 · 실제 값</span>내가 정한 변수</div><div class="cd">:root { <b>--primary</b>: oklch(0.618 0.0778 65.5444); }</div></div>
<div class="dn">↓</div>
<div class="st"><div class="lb"><span>2 · 번역표</span>Tailwind의 이름에 잇기</div><div class="cd hot">@theme inline { <b>--color-primary</b>: var(<b>--primary</b>); }</div></div>
<div class="dn">↓</div>
<div class="st"><div class="lb"><span>3 · 만들어진 CSS</span>Tailwind가 만든 클래스</div><div class="cd">.<b>bg-primary</b> { background-color: var(<b>--primary</b>); }</div></div>
<div class="dn">↓</div>
<div class="st"><div class="lb"><span>4 · 쓰는 곳</span>HTML</div><div class="cd">&lt;button class="<b>bg-primary</b>"&gt;다시 읽기&lt;/button&gt;</div></div>
</div>
<div class="foot">3번은 Tailwind CSS 4.3.3으로 직접 컴파일해 나온 결과다. <code>--color-</code>로 시작하는 이름이 색 클래스를 만든다 (Tailwind 문서)</div>''')

# 06: 세 경우 비교
page('s_06', '''.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;align-items:stretch}
.b{display:flex;flex-direction:column}
.cap{font-size:15.5px;font-weight:700;color:#c0eb75;margin-top:12px;margin-bottom:5px}
.cd{font-size:15.5px}
.res{margin-top:auto;padding-top:12px;font-size:18px;color:#e9fac8;line-height:1.45;word-break:keep-all}
.res b{color:#fff}''',
'''<div class="k">같은 클래스 bg-primary, CSS만 세 가지</div><h1>연결이 있어야 클래스가 생긴다</h1>
<div class="g3">
<div class="b"><div class="s">경우 1</div><div class="t">연결 없음</div><div class="cap">내가 쓴 것</div><div class="cd"><i>(@theme 없음)</i></div><div class="cap">만들어진 클래스</div><div class="cd"><i>(없음)</i></div><div class="res"><b>클래스를 써도 아무 일도 없다.</b> Tailwind가 그 이름을 모른다</div></div>
<div class="b"><div class="s">경우 2</div><div class="t">@theme</div><div class="cap">내가 쓴 것</div><div class="cd">@theme { --color-primary: var(--primary); }</div><div class="cap">만들어진 클래스</div><div class="cd">.bg-primary { background-color: var(<b>--color-primary</b>); }</div><div class="res">클래스는 생긴다. 다만 <b>변수를 한 번 거쳐서</b> 간다</div></div>
<div class="b hot"><div class="s">경우 3</div><div class="t">@theme inline</div><div class="cap">내가 쓴 것</div><div class="cd">@theme inline { --color-primary: var(--primary); }</div><div class="cap">만들어진 클래스</div><div class="cd">.bg-primary { background-color: var(<b>--primary</b>); }</div><div class="res">클래스가 <b>내 변수를 바로 가리킨다</b></div></div>
</div>
<div class="foot">lab.mjs로 Tailwind CSS 4.3.3에 세 가지 CSS를 넣어 컴파일한 결과 (2026-12-27 실행)</div>''')

# 09: 변수는 정의된 곳에서 풀린다
page('s_09', '''.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.lv{border-radius:14px;padding:12px 14px;background:#132008;border:2px solid #4a6b1c;margin-top:10px}
.lv .n{font-size:15.5px;font-weight:700;color:#c0eb75;margin-bottom:4px}
.lv .m{font-size:15.5px;color:#d8f5a2;line-height:1.5;word-break:break-all}
.lv .m b{color:#fff}
.in{margin-left:22px}.in2{margin-left:44px}
.v{margin-top:12px;font-size:18.5px;line-height:1.5;color:#e9fac8;word-break:keep-all}
.v b{color:#fff}
.bad{color:#ffa8a8;font-weight:700}.ok{color:#b2f2bb;font-weight:700}''',
'''<div class="k">inline이 왜 필요한가</div><h1>변수는 정의된 곳에서 값이 정해진다</h1>
<div class="two">
<div class="b"><div class="s">@theme (inline 없음)</div>
<div class="lv"><div class="n">:root</div><div class="m">--primary: 밝은 값<br><b>--color-primary: var(--primary)</b> → 여기서 밝은 값으로 정해진다</div></div>
<div class="lv in"><div class="n">.dark 영역</div><div class="m">--primary: 어두운 값</div></div>
<div class="lv in2"><div class="n">버튼 .bg-primary</div><div class="m">var(--color-primary)</div></div>
<div class="v">버튼은 위에서 정해진 값을 물려받는다. <span class="bad">.dark 안인데도 밝은 값</span></div></div>
<div class="b hot"><div class="s">@theme inline</div>
<div class="lv"><div class="n">:root</div><div class="m">--primary: 밝은 값</div></div>
<div class="lv in"><div class="n">.dark 영역</div><div class="m"><b>--primary: 어두운 값</b></div></div>
<div class="lv in2"><div class="n">버튼 .bg-primary</div><div class="m">var(--primary)</div></div>
<div class="v">버튼이 가장 가까운 곳의 값을 직접 읽는다. <span class="ok">.dark 안에서는 어두운 값</span></div></div>
</div>
<div class="foot">Tailwind 문서 Referencing other variables의 설명을 색 토큰에 옮겨 그린 것. 아래 실험에서 같은 결과를 확인했다</div>''')

# 11: 실제 화면 - 중첩된 .dark
page('s_11', '''.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}
img{display:block;width:100%;border-radius:14px;border:3px solid #4a6b1c;margin-top:12px}
.kv{margin-top:12px;font-size:17.5px;line-height:1.55;color:#e9fac8;word-break:keep-all}
.kv b{color:#fff}.kv .m{font-size:15px;color:#d8f5a2}''',
'''<div class="k">같은 HTML, 연결 방식만 다르다</div><h1>.dark 안의 버튼 색이 달라진다</h1>
<div class="two">
<div class="b"><div class="s">@theme (inline 없음)</div><img src="s_shot_theme.png"><div class="kv">두 버튼의 색이 <b>같다.</b><br><span class="m">바깥: oklch(0.618 ...)<br>.dark 안: oklch(0.618 ...)</span></div></div>
<div class="b hot"><div class="s">@theme inline</div><img src="s_shot_inline.png"><div class="kv">.dark 안의 버튼만 <b>어두운 모드의 값</b>이다.<br><span class="m">바깥: oklch(0.618 ...)<br>.dark 안: oklch(0.7264 ...)</span></div></div>
</div>
<div class="foot">두 화면은 Chromium 158이 실제로 그린 것이다 (Tailwind CSS 4.3.3으로 컴파일, 2026-12-27). 아래 숫자는 check_dark.py가 읽은 배경색의 앞부분</div>''')

# 15: 실제 화면 - 글꼴 세 경우
page('s_15', '''.rw{display:grid;grid-template-columns:400px 520px;gap:20px;align-items:center;margin-bottom:14px;justify-content:center}
.lb{border-radius:18px;padding:16px 18px;background:#1b2b0c;border:3px solid #4a6b1c}
.lb.bad{border-color:#ff8787}.lb.ok{border-color:var(--ac)}
.lb .cd{margin-top:8px;font-size:15px;padding:9px 12px}
.lb .d{font-size:17px}
img{display:block;width:520px;height:120px;object-fit:cover;object-position:top;border-radius:14px;border:3px solid #4a6b1c}''',
'''<div class="k">@theme inline 안의 글꼴 줄</div><h1>같은 이름을 가리키면 값이 있어야 한다</h1>
<div class="rw"><div class="lb"><div class="s">경우 1 · :root에 값이 있다</div><div class="cd">:root { --font-sans: Lora, serif; }<br>--font-sans: var(--font-sans);</div><div class="d">실제로 쓰인 글꼴: <b>Lora</b></div></div><img src="s_shot_f1.png"></div>
<div class="rw"><div class="lb bad"><div class="s">경우 2 · 값은 다른 이름에 있다</div><div class="cd">.font-vars { --font-lora: Lora, serif; }<br>--font-sans: var(--font-sans);</div><div class="d">실제로 쓰인 글꼴: <b>Inter</b> (Lora가 아니다)</div></div><img src="s_shot_f2.png"></div>
<div class="rw"><div class="lb ok"><div class="s">경우 3 · 값이 있는 변수를 가리킨다</div><div class="cd">.font-vars { --font-lora: Lora, serif; }<br>--font-sans: var(--font-lora);</div><div class="d">실제로 쓰인 글꼴: <b>Lora</b></div></div><img src="s_shot_f3.png"></div>
<div class="foot">오른쪽 세 장은 Chromium 158이 실제로 그린 화면이다 (2026-12-27). 글꼴 이름은 check_font.py가 Chromium에 물어 얻은 값이다. 각 상자의 둘째 줄은 @theme inline 안에 적은 줄</div>''')

# 16: 왼쪽 이름과 오른쪽 이름
page('s_16', '''.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}
.cd{margin-top:12px;font-size:16px}
.tag{display:inline-block;margin-top:12px;font-size:16px;font-weight:700;border-radius:999px;padding:3px 14px}
.tag.ok{background:#2b8a3e;color:#ebfbee}.tag.warn{background:#e67700;color:#fff9db}''',
'''<div class="k">@theme inline의 한 줄 읽는 법</div><h1>왼쪽은 이름, 오른쪽은 값이 있는 곳</h1>
<div class="g3">
<div class="b"><div class="s">이름이 서로 다르다</div><div class="cd">--color-primary: var(<b>--primary</b>);</div><div class="d">왼쪽은 Tailwind가 정한 이름이고 오른쪽은 내 변수다. 헷갈릴 일이 없다</div><div class="tag ok">색 토큰이 이 꼴</div></div>
<div class="b"><div class="s">이름이 같다</div><div class="cd">--font-sans: var(<b>--font-sans</b>);</div><div class="d"><code>--font-sans</code>라는 이름에 <b>실제 값이 따로 있어야</b> 한다. 없으면 자기 자신을 가리킬 뿐이다</div><div class="tag warn">값이 어디 있는지 확인</div></div>
<div class="b hot"><div class="s">값이 있는 원본을 가리킨다</div><div class="cd">--font-sans: var(<b>--font-lora</b>);</div><div class="d">글꼴 값을 가진 변수의 이름을 오른쪽에 적는다. Tailwind 문서의 예시도 이 꼴이다</div><div class="tag ok">권하는 꼴</div></div>
</div>
<div class="foot">tweakcn이 내보낸 코드는 가운데 꼴이고, 같은 코드의 <code>:root</code>에 <code>--font-sans</code> 값이 함께 들어 있어서 동작한다</div>''')

# 17: 정리
page('s_17', '''.li{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;border-radius:18px;padding:15px 20px;background:#1b2b0c;border:3px solid #4a6b1c;margin-bottom:12px}
.n{width:56px;height:56px;border-radius:50%;background:var(--ac);color:#0f1a05;font-size:28px;font-weight:900;display:flex;align-items:center;justify-content:center}
.x{font-size:21.5px;font-weight:700;color:#fff;line-height:1.45;word-break:keep-all}
.x span{color:#c0eb75;font-weight:500}''',
'''<div class="k">정리</div><h1>@theme inline, 다섯 줄로</h1>
<div class="li"><div class="n">1</div><div class="x">@theme은 변수로 클래스를 만드는 자리다. <span>--color-primary가 있어야 bg-primary가 생긴다</span></div></div>
<div class="li"><div class="n">2</div><div class="x">실제 색 값은 :root와 .dark에 둔다. <span>@theme inline은 그 값을 가리키기만 한다</span></div></div>
<div class="li"><div class="n">3</div><div class="x">inline을 쓰면 클래스가 내 변수를 바로 가리킨다. <span>var(--primary)</span></div></div>
<div class="li"><div class="n">4</div><div class="x">inline이 없으면 변수가 :root에서 정해져 버린다. <span>안쪽 .dark의 값이 닿지 않는다</span></div></div>
<div class="li"><div class="n">5</div><div class="x">오른쪽에는 값이 실제로 있는 변수를 적는다. <span>같은 이름을 가리킬 때는 값이 있는지 확인한다</span></div></div>''')
print('ok')
