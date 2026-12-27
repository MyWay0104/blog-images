# 월요일(12/28) 글 "GPT 뜻"의 도식 HTML을 만든다: p_02, p_06, p_11, p_13, p_18, p_19 (그림으로 바꾸는 일은 mk_mon9_dia.sh)
HEAD = '<html><head><meta charset="utf-8"><link rel="stylesheet" href="dia.css"><style>:root{--bg:#1a0f05;--fg:#fff4e6;--ac:#ff922b}\n'
BASE = '''.b{border-radius:20px;padding:22px 24px;background:#2a1808;border:3px solid #7a4a17;min-width:0}
.b.hot{border-color:var(--ac)}
.t{font-size:28px;font-weight:900;color:#fff}
.d{font-size:19px;color:#ffe8cc;line-height:1.5;margin-top:8px;word-break:keep-all}
.d b{color:#fff}
.foot{margin-top:22px;font-size:16.5px;color:#ffc078;text-align:center;line-height:1.5;word-break:keep-all}
'''
def page(name, css, body):
    open(name + '.html', 'w', encoding='utf-8').write(HEAD + BASE + css + '</style></head><body><div id="card">\n' + body + '\n</div></body></html>')

# 02: 세 글자의 뜻
page('p_02', '''.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}
.L{font-size:120px;font-weight:900;line-height:1;color:var(--ac)}
.w{font-size:27px;font-weight:900;color:#fff;margin-top:10px}
.q{display:inline-block;margin-top:12px;font-size:17px;font-weight:700;color:#1a0f05;background:#ffc078;border-radius:999px;padding:3px 14px}''',
'''<div class="k">GPT = Generative Pre-trained Transformer</div><h1>세 글자가 답하는 세 가지 질문</h1>
<div class="g3">
<div class="b"><div class="L">G</div><div class="w">Generative</div><div class="q">무엇을 하나</div><div class="d"><b>만들어 낸다.</b> 다음에 올 단어(토큰)를 하나씩 예측해 글을 이어 쓴다</div></div>
<div class="b"><div class="L">P</div><div class="w">Pre-trained</div><div class="q">어떻게 배웠나</div><div class="d"><b>미리 배웠다.</b> 답을 달지 않은 많은 글로 먼저 학습해 둔다</div></div>
<div class="b"><div class="L">T</div><div class="w">Transformer</div><div class="q">어떤 구조인가</div><div class="d"><b>구조의 이름이다.</b> 2017년 논문에서 나온, attention만으로 글을 읽는 신경망 구조</div></div>
</div>
<div class="foot">논문 Attention Is All You Need(2017)와 OpenAI 논문 Improving Language Understanding by Generative Pre-Training(2018)의 설명을 옮긴 것 (2026-12-27 확인)</div>''')

# 06: 두 단계
page('p_06', '''.row{display:grid;grid-template-columns:1fr 70px 1fr;align-items:stretch}
.ar{display:flex;align-items:center;justify-content:center;font-size:46px;font-weight:900;color:var(--ac)}
.s{font-size:18px;font-weight:700;color:#ffc078;letter-spacing:.5px}
.kv{margin-top:14px;font-size:18.5px;line-height:1.5;color:#ffe8cc;word-break:keep-all}
.kv i{font-style:normal;display:block;font-size:15.5px;font-weight:700;color:#ffa94d;margin-top:10px}
.kv b{color:#fff}''',
'''<div class="k">OpenAI 2018년 논문의 방법</div><h1>먼저 배우고, 나중에 맞춘다</h1>
<div class="row">
<div class="b hot"><div class="s">1단계</div><div class="t">pre-training</div><div class="kv"><i>쓰는 글</i>답(라벨)이 달리지 않은 많은 글<i>하는 일</i><b>앞의 토큰들을 보고 다음 토큰 맞히기</b><i>논문의 데이터</i>책 7,000권 이상 (BooksCorpus)</div></div>
<div class="ar">→</div>
<div class="b"><div class="s">2단계</div><div class="t">fine-tuning</div><div class="kv"><i>쓰는 글</i>답(라벨)이 달린 작은 데이터<i>하는 일</i>문장 분류, 질의응답 같은 <b>과제 하나에 맞추기</b><i>바뀌는 것</i>논문은 모델 구조를 거의 바꾸지 않는다고 적었다</div></div>
</div>
<div class="foot">GPT의 P(Pre-trained)는 1단계를 가리킨다. OpenAI 공식 글(2018-06-11)과 논문 3장, 4.1절의 설명을 옮긴 것</div>''')

# 11: 이름이 붙기까지
page('p_11', '''.tl{display:grid;grid-template-columns:150px 1fr;gap:14px 18px;align-items:stretch}
.dt{display:flex;align-items:center;justify-content:center;border-radius:16px;background:#3a2109;border:3px solid #7a4a17;font-size:25px;font-weight:900;color:#ffc078}
.dt.hot{background:var(--ac);border-color:var(--ac);color:#1a0f05}
.nm{font-size:21px;font-weight:900;color:#fff;word-break:keep-all}
.qq{font-size:18.5px;color:#ffe8cc;line-height:1.5;margin-top:6px;word-break:keep-all}
.qq b{color:#ffa94d}''',
'''<div class="k">이름을 원문에서 따라가 보면</div><h1>GPT라는 이름이 붙기까지</h1>
<div class="tl">
<div class="dt">2017-06</div><div class="b"><div class="nm">논문 Attention Is All You Need</div><div class="qq"><b>Transformer</b>라는 구조가 나왔다</div></div>
<div class="dt">2018-06</div><div class="b"><div class="nm">OpenAI 논문 ... by Generative Pre-Training</div><div class="qq">제목에 <b>Generative Pre-Training</b>이 있다. 본문에서 GPT라는 약어는 찾지 못했다. 표에 적힌 모델 이름은 Finetuned Transformer LM</div></div>
<div class="dt hot">2018-10</div><div class="b hot"><div class="nm">BERT 논문 (다른 연구진)</div><div class="qq">위 모델을 <b>the Generative Pre-trained Transformer (OpenAI GPT)</b>라고 불렀다. 제가 찾은 가장 이른 표기</div></div>
<div class="dt">2019-02</div><div class="b"><div class="nm">OpenAI 공식 글</div><div class="qq">새 모델을 <b>GPT-2 (a successor to GPT)</b>라고 소개했다</div></div>
</div>
<div class="foot">각 자료의 원문에서 직접 확인한 표기 (2026-12-27). 이 약어를 누가 처음 썼는지는 확인하지 못했다</div>''')

# 13: 예제와 GPT의 대응
page('p_13', '''.tb{display:grid;grid-template-columns:120px 1fr 1fr;gap:12px}
.hd{font-size:18px;font-weight:700;color:#ffc078;text-align:center;padding:2px 0}
.L{display:flex;align-items:center;justify-content:center;border-radius:18px;background:var(--ac);color:#1a0f05;font-size:64px;font-weight:900}
.c{border-radius:18px;padding:16px 18px;background:#2a1808;border:3px solid #7a4a17;font-size:18.5px;line-height:1.5;color:#ffe8cc;word-break:keep-all}
.c b{color:#fff}.c.no{border-style:dashed}
.c code{font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace;font-size:17px;color:#ffa94d}''',
'''<div class="k">작은 예제에 세 글자를 대어 보면</div><h1>표 자리에 Transformer가 들어간다</h1>
<div class="tb">
<div></div><div class="hd">이 글의 예제 (next_word.py)</div><div class="hd">2018년 논문의 모델</div>
<div class="L">P</div><div class="c"><code>learn(NOTES)</code><br>문장 5개로 <b>다음 단어 표</b>를 미리 만든다</div><div class="c">책 7,000권 이상의 글로 <b>다음 토큰 맞히기</b>를 미리 학습한다</div>
<div class="L">G</div><div class="c"><code>generate(table, start)</code><br>표를 보고 다음 단어를 <b>하나씩 붙인다</b></div><div class="c">다음 토큰의 확률을 계산한다. 그 결과를 <b>하나씩 이어 붙이면</b> 글이 된다</div>
<div class="L">T</div><div class="c no"><b>없다.</b> 표는 바로 앞 단어 하나만 본다. 그래서 앞에 수필이 나왔다는 것을 잊는다</div><div class="c"><b>12층 Transformer.</b> 앞에 나온 토큰 여러 개를 함께 본다. 학습은 512토큰 단위로 했다</div>
</div>
<div class="foot">예제는 GPT가 아니다. 미리 배운 것으로 다음 조각을 고른다는 뼈대만 같다. 오른쪽은 OpenAI 논문(2018) 3.1절과 4.1절의 내용</div>''')

# 18: GPT / ChatGPT / GPTs
page('p_18', '''.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}
.tag{display:inline-block;font-size:16.5px;font-weight:700;color:#1a0f05;background:#ffc078;border-radius:999px;padding:3px 14px;margin-bottom:12px}
.t{font-size:38px}
.ex{margin-top:12px;font-size:16.5px;color:#ffc078;line-height:1.5;word-break:keep-all}
.old{border-style:dashed}''',
'''<div class="k">글자는 비슷하지만 가리키는 것이 다르다</div><h1>GPT, ChatGPT, GPTs</h1>
<div class="g3">
<div class="b hot"><div class="tag">모델</div><div class="t">GPT</div><div class="d">OpenAI가 내놓는 <b>모델 계열의 이름</b>. 미리 학습해 둔 모델이다</div><div class="ex">예: GPT-2, GPT-6.1 Terra<br>(버전 숫자와 모델 이름이 붙는다)</div></div>
<div class="b"><div class="tag">서비스</div><div class="t">ChatGPT</div><div class="d">그 모델을 골라 쓰는 <b>서비스</b>. 웹이나 앱으로 접속한다</div><div class="ex">질문을 보내면 ChatGPT가 이미 골라 둔 모델이 답한다</div></div>
<div class="b old"><div class="tag">맞춤 설정</div><div class="t">GPTs</div><div class="d">특정 목적에 맞게 설정한 <b>ChatGPT의 한 버전</b> (custom GPTs)</div><div class="ex">2026-12-11에 종료한다고 공지됨<br>(유예가 승인된 일부는 2027-02-28)</div></div>
</div>
<div class="foot">OpenAI 도움말 세 문서의 설명을 옮긴 것 (2026-12-27 확인). 모델 이름과 일정은 바뀔 수 있다</div>''')

# 19: 정리
page('p_19', '''.li{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;border-radius:18px;padding:16px 20px;background:#2a1808;border:3px solid #7a4a17;margin-bottom:12px}
.n{width:56px;height:56px;border-radius:50%;background:var(--ac);color:#1a0f05;font-size:28px;font-weight:900;display:flex;align-items:center;justify-content:center}
.x{font-size:22px;font-weight:700;color:#fff;line-height:1.45;word-break:keep-all}
.x span{color:#ffc078;font-weight:500}''',
'''<div class="k">정리</div><h1>GPT 세 글자, 다섯 줄로</h1>
<div class="li"><div class="n">1</div><div class="x">GPT = Generative Pre-trained Transformer</div></div>
<div class="li"><div class="n">2</div><div class="x">G 만들어 낸다 · P 미리 배웠다 · T 구조의 이름 <span>(2017년 논문)</span></div></div>
<div class="li"><div class="n">3</div><div class="x">2018년 OpenAI 논문의 제목은 Generative Pre-Training. <span>본문에서 GPT라는 약어는 찾지 못했다</span></div></div>
<div class="li"><div class="n">4</div><div class="x">GPT는 모델, ChatGPT는 그 모델을 쓰는 서비스</div></div>
<div class="li"><div class="n">5</div><div class="x">디스크의 GPT(GUID 파티션 테이블)는 글자만 같은 다른 말</div></div>''')
print('ok')
