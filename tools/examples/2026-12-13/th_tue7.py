from thumb import make
ac='#ff922b'
# 핵심 질문: 응답을 기다리다 멈추면 나오는 KeyboardInterrupt는 무엇을 말하는가? / 분위기: 문제 해결 / 팔레트: 짙은 갈색 배경 + 주황 / 중심 오브젝트: 요청에서 응답으로 가는 선 한 줄. 가운데의 정지 블록이 그 선을 끊는다
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a3208"/><stop offset="1" stop-color="#2e1c0a"/></linearGradient></defs>
<!-- 왼쪽: 요청을 보낸 쪽 -->
<circle cx="150" cy="270" r="66" fill="#4a2a08" stroke="{ac}" stroke-width="7"/><path d="M128 234 L 190 270 L 128 306 Z" fill="{ac}"/>
<text x="150" y="412" text-anchor="middle" font-size="36" font-weight="900" fill="#ffd8a8">요청</text>
<!-- 지나온 구간: 밝은 선 -->
<path d="M232 270 H446" stroke="{ac}" stroke-width="14" stroke-linecap="round"/>
<!-- 가운데: 정지 블록 -->
<rect x="462" y="182" width="176" height="176" rx="34" fill="{ac}" opacity=".42" filter="url(#g)"/>
<rect x="462" y="182" width="176" height="176" rx="34" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<rect x="514" y="234" width="72" height="72" rx="12" fill="{ac}"/>
<text x="550" y="424" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">Ctrl+C</text>
<!-- 남은 구간: 흐린 점선 -->
<path d="M664 270 H836" stroke="#8a5218" stroke-width="12" stroke-linecap="round" stroke-dasharray="2 30"/>
<!-- 오른쪽: 아직 오지 않은 응답 -->
<rect x="856" y="204" width="160" height="132" rx="24" fill="#2e1c0a" stroke="#8a5218" stroke-width="6"/>
<circle cx="900" cy="270" r="9" fill="#8a5218"/><circle cx="936" cy="270" r="9" fill="#8a5218"/><circle cx="972" cy="270" r="9" fill="#8a5218"/>
<text x="936" y="412" text-anchor="middle" font-size="36" font-weight="900" fill="#a8702c">응답</text>'''
make('th_tue7','/home/claude/out/tue/화_01_썸네일.png','#120a03','#4a2a08',ac,'기다리다 멈추면','나오는 오류','Python KeyboardInterrupt와 traceback',svg,fs=116)
