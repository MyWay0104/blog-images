from thumb import make
ac='#ff922b'
# 핵심 질문: GPT 세 글자는 무엇의 줄임말인가? / 분위기: 풀어 보기 / 팔레트: 짙은 갈색 배경 + 주황 / 중심 오브젝트: 글자 타일 세 개(G, P, T). 타일 아래에 뜻을 그림으로 둔다: G는 한 칸씩 늘어나는 칸, P는 쌓인 책, T는 서로 이어진 점
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a3210"/><stop offset="1" stop-color="#2a1706"/></linearGradient></defs>
<!-- 글자 타일 세 개 -->
<rect x="80" y="30" width="280" height="290" rx="40" fill="{ac}" opacity=".28" filter="url(#g)"/>
<rect x="80" y="30" width="280" height="290" rx="40" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<rect x="400" y="30" width="280" height="290" rx="40" fill="url(#b)" stroke="#d9730d" stroke-width="7"/>
<rect x="720" y="30" width="280" height="290" rx="40" fill="url(#b)" stroke="#d9730d" stroke-width="7"/>
<text x="220" y="258" text-anchor="middle" font-size="230" font-weight="900" fill="#fff">G</text>
<text x="540" y="258" text-anchor="middle" font-size="230" font-weight="900" fill="#ffd8a8">P</text>
<text x="860" y="258" text-anchor="middle" font-size="230" font-weight="900" fill="#ffd8a8">T</text>
<!-- G: 한 칸씩 늘어나는 칸 -->
<rect x="92" y="400" width="54" height="54" rx="10" fill="#8a4d12"/><rect x="160" y="400" width="54" height="54" rx="10" fill="#b3610f"/><rect x="228" y="400" width="54" height="54" rx="10" fill="#d9730d"/>
<rect x="296" y="400" width="54" height="54" rx="10" fill="{ac}" opacity=".5" filter="url(#g)"/><rect x="296" y="400" width="54" height="54" rx="10" fill="{ac}"/>
<path d="M100 492 H330 M312 476 L332 492 L312 508" fill="none" stroke="#ffc078" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<!-- P: 쌓인 책 -->
<rect x="440" y="470" width="200" height="38" rx="8" fill="#8a4d12"/><rect x="452" y="424" width="188" height="38" rx="8" fill="#b3610f"/><rect x="440" y="378" width="176" height="38" rx="8" fill="#ffa94d"/>
<path d="M462 489 H520 M474 443 H532 M462 397 H520" stroke="#2a1706" stroke-width="6" stroke-linecap="round"/>
<!-- T: 서로 이어진 점 -->
<g stroke="#ffa94d" stroke-width="4" opacity=".7"><path d="M780 400 L780 500 M780 400 L860 500 M780 400 L940 500 M860 400 L780 500 M860 400 L860 500 M860 400 L940 500 M940 400 L780 500 M940 400 L860 500 M940 400 L940 500"/></g>
<circle cx="780" cy="400" r="17" fill="#ffc078"/><circle cx="860" cy="400" r="17" fill="#ffc078"/><circle cx="940" cy="400" r="17" fill="#ffc078"/>
<circle cx="780" cy="500" r="17" fill="{ac}"/><circle cx="860" cy="500" r="17" fill="{ac}"/><circle cx="940" cy="500" r="17" fill="{ac}"/>'''
make('th_mon9','/home/claude/out/mon/월_01_썸네일.png','#1a0f05','#5a3210',ac,'GPT 세 글자의 뜻','ChatGPT와의 차이','Generative · Pre-trained · Transformer',svg,fs=108)
