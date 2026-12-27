# 화요일(12/29) 글 "GPT decoder-only 구조"의 도식 HTML을 만든다: q_02, q_04, q_06, q_10, q_14, q_16, q_18 (그림으로 바꾸는 일은 mk_tue9_dia.sh)
# q_14는 /work/reading-notes-mask/mask_demo.py 를 실행해 저장한 값(run9/tue_mask.json)을 그대로 읽어 칠한다
import json
HEAD = '<html><head><meta charset="utf-8"><link rel="stylesheet" href="dia.css"><style>:root{--bg:#1a0710;--fg:#fff0f6;--ac:#f06595}\n'
BASE = '''.b{border-radius:20px;padding:20px 22px;background:#2b0f1c;border:3px solid #7a2748;min-width:0}
.b.hot{border-color:var(--ac)}
.b.off{border-style:dashed;opacity:.55}
.t{font-size:27px;font-weight:900;color:#fff}
.d{font-size:18.5px;color:#ffdeeb;line-height:1.5;margin-top:8px;word-break:keep-all}
.d b{color:#fff}
.s{font-size:17px;font-weight:700;color:#faa2c1;letter-spacing:.5px}
.foot{margin-top:22px;font-size:16.5px;color:#faa2c1;text-align:center;line-height:1.5;word-break:keep-all}
.ar{display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:900;color:var(--ac)}
'''
def page(name, css, body):
    open(name + '.html', 'w', encoding='utf-8').write(HEAD + BASE + css + '</style></head><body><div id="card">\n' + body + '\n</div></body></html>')

# 02: 한눈에
page('q_02', '''.row{display:grid;grid-template-columns:1.25fr 64px 1fr;align-items:stretch}
.in{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px}
.m{border-radius:16px;padding:14px 16px;background:#3a1426;border:3px solid #a33a63;font-size:18px;color:#ffdeeb;line-height:1.45;word-break:keep-all}
.m b{display:block;font-size:23px;font-weight:900;color:#fff;margin-bottom:4px}
.m.off{border-style:dashed;opacity:.5}.m.hot{border-color:var(--ac);background:#4a1730}
.why{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;margin-top:18px}
.w{border-radius:16px;padding:14px 16px;background:#2b0f1c;border:3px solid #7a2748;font-size:18px;line-height:1.45;color:#ffdeeb;word-break:keep-all}
.w i{font-style:normal;display:block;font-size:15.5px;font-weight:700;color:var(--ac);margin-bottom:4px}''',
'''<div class="k">GPT는 Transformer를 채택했다. 다만 전부는 아니다</div><h1>디코더 쪽만 가져왔다</h1>
<div class="row">
<div class="b"><div class="s">2017 · 원래의 Transformer (번역)</div><div class="in"><div class="m"><b>인코더</b>원문을 한꺼번에 읽는다</div><div class="m"><b>디코더</b>번역문을 한 토큰씩 쓴다</div></div></div>
<div class="ar">→</div>
<div class="b hot"><div class="s">2018 · GPT</div><div class="in" style="grid-template-columns:1fr"><div class="m hot"><b>디코더 블록 12층</b>인코더와, 인코더를 보는 층은 없다</div></div></div>
</div>
<div class="why">
<div class="w"><i>이유 1</i>따로 읽어 둘 원문이 없다. 읽는 글과 쓰는 글이 같은 한 줄이다</div>
<div class="w"><i>이유 2</i>다음 토큰 맞히기에는 뒤를 가리는 mask가 있는 디코더 쪽이 맞다</div>
<div class="w"><i>이유 3</i>인코더를 빼면 같은 설정에서 파라미터가 거의 절반으로 준다</div>
</div>
<div class="foot">Attention Is All You Need(2017), OpenAI 논문(2018), Liu 외 논문(2018)의 설명을 옮긴 것 (2026-12-27 확인)</div>''')

# 04: 번역에서 인코더와 디코더가 맡는 일
page('q_04', '''.fl{display:grid;grid-template-columns:150px 30px 1fr 30px 1fr 30px 150px;align-items:stretch}
.io{display:flex;flex-direction:column;justify-content:center;text-align:center;border-radius:16px;background:#3a1426;border:3px dashed #a33a63;padding:12px 8px;font-size:18px;color:#ffdeeb;line-height:1.4;word-break:keep-all}
.io b{font-size:21px;color:#fff}
.a2{display:flex;align-items:center;justify-content:center;font-size:28px;font-weight:900;color:var(--ac)}
.z{margin-top:10px;display:inline-block;font-size:16px;font-weight:700;color:#1a0710;background:#faa2c1;border-radius:999px;padding:3px 12px}''',
'''<div class="k">원래의 Transformer는 번역 모델이었다</div><h1>읽는 쪽과 쓰는 쪽이 나뉘어 있다</h1>
<div class="fl">
<div class="io"><b>원문</b>전체가 이미 주어져 있다</div><div class="a2">→</div>
<div class="b"><div class="t">인코더</div><div class="d">원문 전체를 한꺼번에 읽어 <b>숫자 표현 z</b>로 바꾼다. 앞뒤를 가리지 않고 본다</div><div class="z">읽는 쪽</div></div><div class="a2">→</div>
<div class="b hot"><div class="t">디코더</div><div class="d">z와 <b>지금까지 쓴 번역문</b>을 보고 다음 토큰 하나를 쓴다. 쓴 것은 다시 입력이 된다</div><div class="z">쓰는 쪽</div></div><div class="a2">→</div>
<div class="io"><b>번역문</b>한 토큰씩 늘어난다</div>
</div>
<div class="foot">Attention Is All You Need 3장 첫 문단의 설명을 그림으로 옮긴 것. 이렇게 앞에서 쓴 것을 다시 넣어 가며 쓰는 방식을 auto-regressive라고 한다</div>''')

# 06: 층 비교
page('q_06', '''.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;align-items:end}
.col{display:flex;flex-direction:column;gap:10px}
.hd{font-size:23px;font-weight:900;color:#fff;text-align:center}
.sub{font-size:16px;color:#faa2c1;text-align:center;margin-top:-4px;margin-bottom:4px}
.ly{border-radius:16px;padding:14px 16px;background:#2b0f1c;border:3px solid #7a2748;font-size:18px;line-height:1.4;color:#ffdeeb;word-break:keep-all}
.ly b{display:block;font-size:20px;color:#fff}
.ly.mk{border-color:var(--ac);background:#4a1730}
.ly.x{border-style:dashed;opacity:.45}''',
'''<div class="k">한 층 안을 들여다보면</div><h1>GPT의 블록은 디코더 층에서 하나를 뺀 것</h1>
<div class="g3">
<div class="col"><div class="hd">인코더 층</div><div class="sub">하위 층 2개</div><div class="ly"><b>feed-forward</b>위치마다 따로 계산</div><div class="ly"><b>self-attention</b>모든 위치를 본다</div></div>
<div class="col"><div class="hd">디코더 층</div><div class="sub">하위 층 3개</div><div class="ly"><b>feed-forward</b>위치마다 따로 계산</div><div class="ly"><b>인코더를 보는 attention</b>인코더가 낸 결과를 본다</div><div class="ly mk"><b>masked self-attention</b>자기와 앞쪽 위치만 본다</div></div>
<div class="col"><div class="hd">GPT의 블록</div><div class="sub">하위 층 2개 · 12번 쌓는다</div><div class="ly"><b>feed-forward</b>위치마다 따로 계산</div><div class="ly x"><b>인코더를 보는 attention</b>인코더가 없으니 이 층도 없다</div><div class="ly mk"><b>masked self-attention</b>자기와 앞쪽 위치만 본다</div></div>
</div>
<div class="foot">Attention Is All You Need 3.1절과 3.2.3절, OpenAI 논문(2018) 3.1절과 4.1절의 설명을 옮긴 것. 층 사이의 residual connection과 layer normalization은 그리지 않았다</div>''')

# 10: 두 줄과 한 줄
page('q_10', '''.blk{border-radius:20px;padding:20px 22px;background:#2b0f1c;border:3px solid #7a2748;margin-bottom:16px}
.blk.hot{border-color:var(--ac)}
.ttl{font-size:24px;font-weight:900;color:#fff;margin-bottom:12px}
.ln{display:flex;gap:8px;align-items:center;margin-top:8px;flex-wrap:wrap}
.lab{width:150px;font-size:17px;font-weight:700;color:#faa2c1}
.tk{border-radius:10px;padding:7px 14px;background:#3a1426;border:2px solid #a33a63;font-size:20px;font-weight:700;color:#fff}
.tk.q{background:var(--ac);border-color:var(--ac);color:#1a0710}
.tk.sep{background:none;border-style:dashed;color:#faa2c1}
.nt{margin-top:12px;font-size:18.5px;color:#ffdeeb;line-height:1.5;word-break:keep-all}
.nt b{color:#fff}''',
'''<div class="k">인코더가 맡을 일이 있는가</div><h1>번역은 두 줄, GPT의 과제는 한 줄</h1>
<div class="blk"><div class="ttl">번역 · 줄이 둘이다</div>
<div class="ln"><div class="lab">읽는 글 (원문)</div><div class="tk">I</div><div class="tk">read</div><div class="tk">a</div><div class="tk">novel</div></div>
<div class="ln"><div class="lab">쓰는 글 (번역문)</div><div class="tk">나는</div><div class="tk">소설을</div><div class="tk q">?</div></div>
<div class="nt">읽는 글이 따로 있으니 <b>읽는 쪽(인코더)</b>과 <b>쓰는 쪽(디코더)</b>을 나눌 이유가 있다</div></div>
<div class="blk hot"><div class="ttl">다음 토큰 맞히기 · 줄이 하나다</div>
<div class="ln"><div class="lab">읽고 쓰는 글</div><div class="tk">오늘은</div><div class="tk">소설을</div><div class="tk">읽으며</div><div class="tk">문장을</div><div class="tk q">?</div></div>
<div class="nt">읽는 글과 쓰는 글이 <b>같은 한 줄</b>이다. 따로 읽어 둘 원문이 없으니 <b>쓰는 쪽 하나</b>면 된다</div>
<div class="ln" style="margin-top:14px"><div class="lab">덩어리가 둘이면</div><div class="tk">전제 문장</div><div class="tk sep">$</div><div class="tk">가설 문장</div></div>
<div class="nt">OpenAI 논문은 이런 입력도 구분 토큰을 끼워 <b>한 줄로 이어 붙였다</b> (3.3절)</div></div>
<div class="foot">위는 제가 든 예시 문장이다. 한 줄로 이어 붙이는 방식은 OpenAI 논문(2018) 3.3절과 Liu 외 논문(2018) 4.2.3절에 있다</div>''')

# 14: 실행 값으로 칠한 표
R = json.load(open('/home/claude/work/run9/tue_mask.json', encoding='utf-8'))
W = R['words']
def grid(vals, mask):
    h = '<div class="gr"><div></div>' + ''.join(f'<div class="ch">{w}</div>' for w in W)
    for i, row in enumerate(vals):
        h += f'<div class="rh">{W[i]}</div>'
        for j, v in enumerate(row):
            fut = j > i
            cls = 'c' + (' fut' if fut and not mask else '') + (' blk' if fut and mask else '')
            h += f'<div class="{cls}" style="--v:{v}"><span>{v:.2f}</span></div>'
    return h + '</div>'
page('q_14', '''.two{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.cap{font-size:24px;font-weight:900;color:#fff;margin-bottom:10px;text-align:center}
.gr{display:grid;grid-template-columns:76px repeat(5,1fr);gap:5px}
.ch,.rh{font-size:16.5px;font-weight:700;color:#faa2c1;display:flex;align-items:center;justify-content:center}
.c{position:relative;aspect-ratio:1/1;border-radius:9px;background:#2b0f1c;border:2px solid #5a1d36;display:flex;align-items:center;justify-content:center;overflow:hidden}
.c::before{content:"";position:absolute;inset:0;background:#f06595;opacity:var(--v)}
.c span{position:relative;font-size:17px;font-weight:700;color:#fff}
.c.fut{border-color:#ffd43b;border-width:3px}
.c.blk{border-style:dashed;border-color:#7a2748}.c.blk span{color:#7a4a5c}
.lg{margin-top:16px;font-size:18.5px;color:#ffdeeb;line-height:1.55;text-align:center;word-break:keep-all}
.lg b{color:#fff}.lg .y{color:#ffd43b;font-weight:700}''',
'<div class="k">실행해서 나온 값 그대로</div><h1>mask는 표의 오른쪽 위를 0으로 만든다</h1>\n<div class="two"><div><div class="cap">mask 없음</div>' + grid(R['nomask'], False) + '</div><div><div class="cap">mask 있음</div>' + grid(R['mask'], True) + '</div></div>\n'
'<div class="lg">줄은 <b>보는 토큰</b>, 칸은 <b>보이는 토큰</b>이다. 줄의 합은 1이다. <span class="y">노란 테두리</span>는 자기보다 뒤에 있는 토큰을 보는 칸이다.<br>mask가 없으면 "오늘은"이 뒤의 "읽으며"를 0.82만큼 본다. mask가 있으면 뒤쪽 칸이 모두 0.00이 된다</div>\n'
'<div class="foot">mask_demo.py를 실행해 나온 값(소수 둘째 자리)을 그대로 칠한 그림. 가중치는 학습한 값이 아니라 씨앗을 고정한 난수다</div>')

# 16: 학습할 때와 글을 만들 때
page('q_16', '''.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ln{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}
.tk{border-radius:9px;padding:6px 11px;background:#3a1426;border:2px solid #a33a63;font-size:18px;font-weight:700;color:#fff}
.tk.hid{background:none;border-style:dashed;color:#7a4a5c}
.tk.new{background:var(--ac);border-color:var(--ac);color:#1a0710}
.cap2{font-size:16px;font-weight:700;color:#faa2c1;margin-top:14px}''',
'''<div class="k">mask는 왜 필요한가</div><h1>학습할 때는 뒤의 답이 같은 줄에 있다</h1>
<div class="two">
<div class="b hot"><div class="s">학습할 때</div><div class="t">문장 전체가 한꺼번에 들어온다</div>
<div class="cap2">"읽으며" 자리의 숙제: 다음 토큰 맞히기</div>
<div class="ln"><div class="tk">오늘은</div><div class="tk">소설을</div><div class="tk">읽으며</div><div class="tk hid">문장을</div><div class="tk hid">옮겼다</div></div>
<div class="d">정답인 "문장을"이 같은 입력 안에 있다. <b>mask가 뒤쪽을 가려야</b> 답을 베끼지 않고 맞히는 법을 배운다</div></div>
<div class="b"><div class="s">글을 만들 때</div><div class="t">뒤의 토큰은 아직 없다</div>
<div class="cap2">하나를 만들어 붙이고, 다시 넣는다</div>
<div class="ln"><div class="tk">오늘은</div><div class="tk">소설을</div><div class="tk">읽으며</div><div class="tk new">?</div></div>
<div class="d">볼 수 있는 것은 앞에 쓴 것뿐이다. mask를 씌워 배웠기 때문에 <b>배울 때와 쓸 때의 조건이 같다</b></div></div>
</div>
<div class="foot">Attention Is All You Need 3.1절과 3.2.3절의 문장을 바탕으로 한 설명. 점선 칸이 mask로 가려지는 토큰이다</div>''')

# 18: 정리
page('q_18', '''.li{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;border-radius:18px;padding:15px 20px;background:#2b0f1c;border:3px solid #7a2748;margin-bottom:12px}
.n{width:56px;height:56px;border-radius:50%;background:var(--ac);color:#1a0710;font-size:28px;font-weight:900;display:flex;align-items:center;justify-content:center}
.x{font-size:21.5px;font-weight:700;color:#fff;line-height:1.45;word-break:keep-all}
.x span{color:#faa2c1;font-weight:500}''',
'''<div class="k">정리</div><h1>인코더는 뺐다기보다 맡을 일이 없었다</h1>
<div class="li"><div class="n">1</div><div class="x">GPT는 Transformer를 채택했다. <span>디코더 쪽만, 12층으로</span></div></div>
<div class="li"><div class="n">2</div><div class="x">읽어 둘 원문이 따로 없다. <span>입력을 한 줄로 이어 붙인다</span></div></div>
<div class="li"><div class="n">3</div><div class="x">다음 토큰 맞히기에는 뒤를 가리는 mask가 필요하다. <span>없으면 답을 베낀다 (실험에서 4개 중 4개)</span></div></div>
<div class="li"><div class="n">4</div><div class="x">인코더를 빼면 파라미터가 거의 절반으로 준다. <span>Liu 외 논문(2018)</span></div></div>
<div class="li"><div class="n">5</div><div class="x">인코더가 쓸모없다는 뜻은 아니다. <span>앞뒤를 다 봐야 하는 과제에는 BERT처럼 인코더를 쓴다</span></div></div>''')
print('ok')
