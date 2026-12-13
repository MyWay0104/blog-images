from thumb import make
ac='#f783ac'
# 핵심 질문: 문단 바로 아래의 --- 한 줄은 왜 문단을 제목으로 바꾸는가? / 분위기: 문제 해결 / 팔레트: 짙은 자주 배경 + 분홍 / 중심 오브젝트: 종이 두 장. 왼쪽은 가는 줄 두 개와 짧은 선 세 개, 오른쪽은 같은 줄이 굵은 제목으로 바뀐 모습
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a1c2d"/><stop offset="1" stop-color="#2a0f1a"/></linearGradient></defs>
<!-- 왼쪽 종이: 문단과 --- -->
<rect x="96" y="44" width="340" height="356" rx="28" fill="url(#b)" stroke="#7a2e4a" stroke-width="6"/>
<rect x="138" y="104" width="256" height="18" rx="9" fill="#c2607f"/><rect x="138" y="148" width="196" height="18" rx="9" fill="#c2607f"/>
<rect x="138" y="222" width="188" height="24" rx="12" fill="{ac}" opacity=".5" filter="url(#g)"/>
<rect x="138" y="222" width="50" height="22" rx="8" fill="{ac}"/><rect x="207" y="222" width="50" height="22" rx="8" fill="{ac}"/><rect x="276" y="222" width="50" height="22" rx="8" fill="{ac}"/>
<rect x="138" y="312" width="220" height="18" rx="9" fill="#7a2e4a"/>
<text x="266" y="474" text-anchor="middle" font-size="40" font-weight="900" fill="#fcc2d7">문단</text>
<!-- 화살표 -->
<path d="M468 222 H584" stroke="{ac}" stroke-width="13" stroke-linecap="round"/><path d="M566 190 L 626 222 L 566 254 Z" fill="{ac}"/>
<!-- 오른쪽 종이: 제목이 된 문단 -->
<rect x="652" y="44" width="340" height="356" rx="28" fill="{ac}" opacity=".3" filter="url(#g)"/>
<rect x="652" y="44" width="340" height="356" rx="28" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<rect x="690" y="96" width="264" height="46" rx="14" fill="#fff"/><rect x="690" y="160" width="204" height="46" rx="14" fill="#fff"/>
<rect x="690" y="312" width="220" height="18" rx="9" fill="#7a2e4a"/>
<text x="822" y="474" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">제목</text>'''
make('th_wed7','/home/claude/out/wed/수_01_썸네일.png','#14070d','#4a1c2d',ac,'구분선 하나가','제목을 만든다','마크다운 --- 와 Setext 제목',svg,fs=116)
