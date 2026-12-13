from thumb import make
ac='#a9e34b'
# 핵심 질문: 목차 링크로 이동했을 때 제목이 고정 헤더에 가려지는 것을 CSS로 어떻게 막는가? / 분위기: 구조·원리 / 팔레트: 짙은 녹색 배경 + 라임 / 중심 오브젝트: 화면 한 장. 맨 위의 어두운 헤더 띠, 그 아래로 간격을 두고 빛나는 제목 블록, 화면 맨 위에서 제목까지의 거리를 재는 세로 화살표
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#26360f"/><stop offset="1" stop-color="#151d09"/></linearGradient></defs>
<!-- 화면 한 장 -->
<rect x="250" y="20" width="580" height="470" rx="30" fill="url(#b)" stroke="#4a6a1c" stroke-width="6"/>
<!-- 고정 헤더 -->
<path d="M250 50 a30 30 0 0 1 30 -30 h520 a30 30 0 0 1 30 30 v62 h-580 z" fill="#5c7f22"/>
<rect x="610" y="56" width="170" height="20" rx="10" fill="#d8f5a2"/>
<!-- 화면 맨 위에서 제목까지의 거리를 재는 화살표 -->
<path d="M330 34 V228" stroke="{ac}" stroke-width="9" stroke-linecap="round"/><path d="M308 56 L330 28 L352 56" fill="none" stroke="{ac}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M308 206 L330 234 L352 206" fill="none" stroke="{ac}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<text x="376" y="196" font-size="46" font-weight="900" fill="#fff" font-family="DejaVu Sans Mono">5rem</text>
<!-- 제목 블록 -->
<rect x="290" y="246" width="500" height="84" rx="18" fill="{ac}" opacity=".36" filter="url(#g)"/>
<rect x="290" y="246" width="500" height="84" rx="18" fill="#34480f" stroke="{ac}" stroke-width="7"/>
<rect x="322" y="276" width="230" height="26" rx="13" fill="#fff"/>
<!-- 본문 줄 -->
<rect x="290" y="366" width="460" height="18" rx="9" fill="#4a6a1c"/><rect x="290" y="404" width="380" height="18" rx="9" fill="#4a6a1c"/><rect x="290" y="442" width="420" height="18" rx="9" fill="#3b5516"/>
<!-- 라벨 -->
<text x="128" y="86" text-anchor="middle" font-size="36" font-weight="900" fill="#d8f5a2">고정 헤더</text>
<path d="M214 74 H238" stroke="#d8f5a2" stroke-width="6" stroke-linecap="round"/>
<text x="950" y="300" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">제목</text>
<path d="M842 288 H892" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'''
make('th_thu7','/home/claude/out/thu/목_01_썸네일.png','#0c1106','#26360f',ac,'목차를 눌렀는데','제목이 가려질 때','CSS scroll-margin-top과 scroll-behavior',svg,fs=112)
