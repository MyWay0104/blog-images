# 금요일(2027-01-01) 글 "WCAG 명암비 4.5:1 계산 방법"의 도식 HTML을 만든다: t_02, t_06, t_10, t_17, t_19, t_20 (그림으로 바꾸는 일은 mk_fri9_dia.sh)
# t_10, t_17, t_19는 /work/reading-notes-contrast 의 preview.py로 Chromium이 실제로 그린 화면 조각(t_shot_*.png)을 넣는다
HEAD = '<html><head><meta charset="utf-8"><link rel="stylesheet" href="dia.css"><style>:root{--bg:#04201a;--fg:#e6fcf5;--ac:#20c997}\n'
BASE = '''.b{border-radius:20px;padding:20px 22px;background:#0b3a30;border:3px solid #12715b;min-width:0}
.b.hot{border-color:var(--ac)}
.t{font-size:26px;font-weight:900;color:#fff}
.d{font-size:18.5px;color:#c3fae8;line-height:1.5;margin-top:8px;word-break:keep-all}
.d b{color:#fff}
.s{font-size:17px;font-weight:700;color:#63e6be;letter-spacing:.5px}
.foot{margin-top:22px;font-size:16.5px;color:#96f2d7;text-align:center;line-height:1.5;word-break:keep-all}
code,.m{font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace}
code{font-size:.9em;color:#c3fae8}
.cd{border-radius:14px;padding:12px 16px;background:#082b23;border:2px solid #12715b;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:17.5px;color:#c3fae8;line-height:1.5;word-break:break-all}
.cd b{color:#fff;font-weight:700}.cd i{font-style:normal;color:#5fa893}
.chip{display:inline-block;font-size:16px;font-weight:700;border-radius:999px;padding:2px 13px;white-space:nowrap}
.chip.ok{background:#173a22;color:#b2f2bb;border:2px solid #2f9e44}
.chip.bad{background:#4a1c1c;color:#ffc9c9;border:2px solid #e03131}
'''
def page(name, css, body):
    open(name + '.html', 'w', encoding='utf-8').write(HEAD + BASE + css + '</style></head><body><div id="card">\n' + body + '\n</div></body></html>')

# 02: 한눈에
page('t_02', '''.fm{border-radius:22px;padding:26px 24px;background:#0b3a30;border:3px solid var(--ac);text-align:center}
.fm .f{font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:38px;font-weight:700;color:#fff}
.fm .f b{color:var(--ac)}
.fm .n{margin-top:12px;font-size:19px;color:#c3fae8;line-height:1.5;word-break:keep-all}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-top:16px}
.b{display:flex;flex-direction:column}
.big{font-size:54px;font-weight:900;color:var(--ac);line-height:1.1;margin-top:10px}
.big span{font-size:22px;font-weight:700;color:#96f2d7;margin-left:6px}
.src{margin-top:auto;padding-top:12px;font-size:15.5px;font-weight:700;color:#63e6be}''',
'''<div class="k">WCAG의 명암비, 한 장으로</div><h1>두 색의 밝기를 구해 나눈 값이다</h1>
<div class="fm"><div class="f">명암비 = (<b>L1</b> + 0.05) / (<b>L2</b> + 0.05)</div>
<div class="n">L1은 밝은 색의 상대 휘도, L2는 어두운 색의 상대 휘도다. 값은 1부터 21까지 나온다</div></div>
<div class="g3">
<div class="b"><div class="s">일반 글자</div><div class="big">4.5:1<span>이상</span></div><div class="d">본문, 버튼의 글자, 흐린 안내 글자가 모두 여기에 든다</div><div class="src">WCAG 2.2 · 1.4.3 (AA)</div></div>
<div class="b"><div class="s">큰 글자</div><div class="big">3:1<span>이상</span></div><div class="d">18pt 이상이거나, 14pt 이상이면서 굵은 글자</div><div class="src">WCAG 2.2 · 1.4.3 (AA)</div></div>
<div class="b"><div class="s">화면 요소와 그래픽</div><div class="big">3:1<span>이상</span></div><div class="d">요소를 알아보는 데 필요한 경계나 표시, 내용을 이해하는 데 필요한 그래픽</div><div class="src">WCAG 2.2 · 1.4.11 (AA)</div></div>
</div>
<div class="foot">판정은 반올림하지 않은 값으로 한다. 4.499:1은 4.5:1을 넘지 못한다 (W3C의 Understanding 문서)</div>''')

# 06: 계산 네 단계
page('t_06', '''.st{display:grid;grid-template-columns:236px 1fr;gap:16px;align-items:center}
.lb{font-size:20px;font-weight:900;color:#fff;line-height:1.35}.lb span{display:block;font-size:15.5px;font-weight:700;color:#63e6be;margin-bottom:4px}
.lb em{font-style:normal;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:16.5px;font-weight:700;white-space:nowrap}
.dn{text-align:center;font-size:28px;font-weight:900;color:var(--ac);line-height:1;padding:7px 0 7px 252px}
.c3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
.cd{font-size:17px;text-align:center}
.cd.w{text-align:left}
.cd.hot{border-color:var(--ac);border-width:3px}
.sw{display:flex;gap:14px;align-items:center;margin-bottom:20px}
.sw .bt{background:#a67c52;color:#ffffff;border-radius:10px;padding:10px 22px;font-size:20px;font-weight:700}
.sw .tx{font-size:18.5px;color:#c3fae8}''',
'''<div class="k">#a67c52 바탕 위의 흰 글자</div><h1>색 두 개가 숫자 하나가 되는 과정</h1>
<div class="sw"><div class="bt">다시 읽기</div><div class="tx">바탕 <code>#a67c52</code> · 글자 <code>#ffffff</code> (흰색의 상대 휘도는 1이다)</div></div>
<div class="st"><div class="lb"><span>1 · 0~1로 바꾼다</span>채널 값 / 255</div><div class="c3"><div class="cd">R 166 → <b>0.650980</b></div><div class="cd">G 124 → <b>0.486275</b></div><div class="cd">B 82 → <b>0.321569</b></div></div></div>
<div class="dn">↓</div>
<div class="st"><div class="lb"><span>2 · 선형 값으로 바꾼다</span><em>((c+0.055)/1.055)^2.4</em></div><div class="c3"><div class="cd"><b>0.381326</b></div><div class="cd"><b>0.201556</b></div><div class="cd"><b>0.084376</b></div></div></div>
<div class="dn">↓</div>
<div class="st"><div class="lb"><span>3 · 가중치를 곱해 더한다</span>상대 휘도 L</div><div class="cd w">0.2126 × R + 0.7152 × G + 0.0722 × B = <b>0.231315</b></div></div>
<div class="dn">↓</div>
<div class="st"><div class="lb"><span>4 · 두 휘도로 나눈다</span>명암비</div><div class="cd w hot">(1.000000 + 0.05) / (0.231315 + 0.05) = <b>3.732472</b> → 3.73:1</div></div>
<div class="foot">숫자는 steps.py가 실제로 출력한 값이다. 2단계에서 c가 0.04045 이하이면 c / 12.92를 쓴다 (WCAG 2.2의 relative luminance 정의)</div>''')

# 10: 실제 화면 - 회색 글자 세 가지
page('t_10', '''.rw{display:grid;grid-template-columns:620px 1fr;gap:20px;align-items:center;margin-bottom:16px}
img{display:block;width:620px;height:112px;border-radius:12px;border:3px solid #12715b;box-sizing:content-box;margin:-3px}
.r{font-size:18px;color:#c3fae8;line-height:1.55}
.r b{color:#fff;font-size:24px;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;margin-right:8px}
.r .m{font-size:18px;color:#96f2d7}''',
'''<div class="k">흰 바탕 위의 회색 글자 세 가지</div><h1>눈으로는 같고, 판정은 다르다</h1>
<div class="rw"><img src="t_shot_gray_767676.png"><div class="r"><b>#767676</b><span class="chip ok">통과</span><br><span class="m">4.54:1<br>반올림 전 4.542225</span></div></div>
<div class="rw"><img src="t_shot_gray_76767f.png"><div class="r"><b>#76767f</b><span class="chip bad">미달</span><br><span class="m">표시는 4.50:1<br>반올림 전 4.498575</span></div></div>
<div class="rw"><img src="t_shot_gray_777777.png"><div class="r"><b>#777777</b><span class="chip bad">미달</span><br><span class="m">4.48:1<br>반올림 전 4.478089</span></div></div>
<div class="foot">왼쪽 세 줄은 Chromium 158이 실제로 그린 화면이다 (글자 크기 16px, 2배 배율로 그림). 숫자는 check_basic.py의 출력이고, 기준은 일반 글자의 4.5:1이다</div>''')

# 17: 실제 화면 - 여섯 조합
ROWS = [
    ('primary', 'Primary 버튼', 'primary-foreground / primary', ('3.73', 0), ('6.08', 1)),
    ('muted', 'Muted 영역의 글자', 'muted-foreground / muted', ('4.08', 0), ('7.42', 1)),
    ('hint', '카드 위의 흐린 글자', 'muted-foreground / card', ('4.99', 1), ('6.67', 1)),
    ('destructive', '위험 버튼', 'destructive-foreground / destructive', ('5.26', 1), ('5.26', 1)),
    ('danger', '바탕 위의 위험 색 글자', 'destructive / background', ('4.66', 1), ('2.83', 0)),
    ('input', '바탕 위의 입력창 경계', 'input / background · 이 줄만 기준이 3:1', ('1.35', 0), ('1.48', 0)),
]
def chip(v):
    return f'<span class="chip {"ok" if v[1] else "bad"}">{v[0]} {"통과" if v[1] else "미달"}</span>'
rows = ''.join(f'<div class="lb"><b>{name}</b><span>{tok}</span></div><div class="two">'
               f'<div class="c"><img src="t_shot_light_{key}.png">{chip(li)}</div>'
               f'<div class="c"><img src="t_shot_dark_{key}.png">{chip(da)}</div></div>' for key, name, tok, li, da in ROWS)
page('t_17', '''.two{display:grid;grid-template-columns:465px 465px;gap:20px;justify-content:center;margin-bottom:16px}
.hd{margin-bottom:2px}.hd div{font-size:20px;font-weight:900;color:#63e6be;text-align:center}
.lb{width:950px;margin:0 auto 9px;display:flex;align-items:baseline;gap:14px}
.lb b{font-size:21px;font-weight:900;color:#fff}
.lb span{font-size:15.5px;color:#96f2d7;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace}
.c{position:relative}
.c img{display:block;width:465px;height:108px;border-radius:12px;border:3px solid #12715b;box-sizing:content-box;margin:-3px}
.c .chip{position:absolute;right:10px;bottom:10px;font-size:17px;padding:2px 13px}
h1{margin-bottom:26px}''',
'''<div class="k">독서 노트 화면의 여섯 조합 (글자 / 바탕)</div><h1>짝이 아닌 조합에서도 미달이 나온다</h1>
<div class="two hd"><div>라이트</div><div>다크</div></div>
''' + rows + '''
<div class="foot">화면 조각 12개는 Chromium 158이 실제로 그린 것이다 (글자 크기 14px, 1.5배 배율로 그림). 숫자는 preview.py가 브라우저의 계산값으로 다시 구한 명암비다</div>''')

# 19: 실제 화면 - Primary 버튼의 바탕색 후보
CANDS = [('00', '지금', '#a67c52', '3.73', 0), ('10', '10% 어둡게', '#95704a', '4.47', 0), ('11', '11% 어둡게', '#946e49', '4.58', 1), ('14', '14% 어둡게', '#8f6b47', '4.81', 1), ('17', '17% 어둡게', '#8a6744', '5.12', 1)]
cols = ''.join(f'<div class="c"><img src="t_shot_cand_{k}.png"><div class="n">{name}</div><div class="h">{hx}</div>{chip((v, ok))}</div>' for k, name, hx, v, ok in CANDS)
page('t_19', '''.g5{display:grid;grid-template-columns:repeat(5,180px);gap:15px;justify-content:center}
.c{text-align:center}
.c img{display:block;width:180px;height:96px;border-radius:12px;border:3px solid #12715b;box-sizing:content-box;margin:-3px}
.n{margin-top:16px;font-size:21px;font-weight:900;color:#fff}
.h{font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:18px;color:#96f2d7;margin:4px 0 9px}
.chip{font-size:17px}''',
'''<div class="k">Primary 버튼의 바탕색 후보 (글자는 흰색 그대로)</div><h1>얼마나 어둡게 해야 4.5:1을 넘는가</h1>
<div class="g5">''' + cols + '''</div>
<div class="foot">버튼 다섯 개는 Chromium 158이 실제로 그린 화면이다 (글자 크기 14px, 1.5배 배율로 그림). 색과 숫자는 suggest.py가 계산한 후보다. 어떤 색을 쓸지는 화면을 보고 사람이 정한다</div>''')

# 20: 정리
page('t_20', '''.li{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;border-radius:18px;padding:15px 20px;background:#0b3a30;border:3px solid #12715b;margin-bottom:12px}
.n{width:56px;height:56px;border-radius:50%;background:var(--ac);color:#04201a;font-size:28px;font-weight:900;display:flex;align-items:center;justify-content:center}
.x{font-size:21.5px;font-weight:700;color:#fff;line-height:1.45;word-break:keep-all}
.x span{color:#96f2d7;font-weight:500}''',
'''<div class="k">정리</div><h1>명암비 4.5:1, 다섯 줄로</h1>
<div class="li"><div class="n">1</div><div class="x">명암비는 두 색의 상대 휘도로 구한다. <span>(밝은 쪽 + 0.05) / (어두운 쪽 + 0.05), 1부터 21까지</span></div></div>
<div class="li"><div class="n">2</div><div class="x">일반 글자는 4.5:1, 큰 글자는 3:1 이상이다. <span>요소를 알아보는 데 필요한 경계와 그래픽도 3:1</span></div></div>
<div class="li"><div class="n">3</div><div class="x">판정은 반올림하지 않은 값으로 한다. <span>4.50으로 보여도 미달일 수 있다</span></div></div>
<div class="li"><div class="n">4</div><div class="x">도구가 보여 주는 짝만 보지 않는다. <span>화면에서 실제로 겹치는 조합을 따로 계산한다</span></div></div>
<div class="li"><div class="n">5</div><div class="x">고칠 색은 계산으로 후보를 찾고 사람이 정한다. <span>기준에 딱 맞추지 않고 조금 여유를 둔다</span></div></div>''')
print('ok')
