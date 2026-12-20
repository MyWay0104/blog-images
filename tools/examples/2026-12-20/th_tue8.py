from thumb import make
ac='#fcc419'
# 핵심 질문: 반복되는 일을 피클에 맡길까 Claude Code에 맡길까? / 분위기: 비교·선택 / 팔레트: 짙은 갈색 배경 + 앰버 / 중심 오브젝트: 가운데의 반복 화살표(되풀이되는 일)에서 두 갈래 길이 나와 왼쪽은 수화기, 오른쪽은 터미널 창으로 간다(갈림)
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3d2e08"/><stop offset="1" stop-color="#1c1404"/></linearGradient></defs>
<!-- 가운데: 되풀이되는 일 -->
<circle cx="540" cy="150" r="96" fill="{ac}" opacity=".3" filter="url(#g)"/>
<circle cx="540" cy="150" r="92" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<path d="M496 150 a44 44 0 1 1 20 37" fill="none" stroke="#ffe066" stroke-width="13" stroke-linecap="round"/>
<path d="M486 176 L518 190 L508 156 Z" fill="#ffe066"/>
<!-- 두 갈래 -->
<path d="M468 208 C380 270 300 270 250 330" fill="none" stroke="#e67700" stroke-width="11" stroke-linecap="round" stroke-dasharray="2 26"/>
<path d="M612 208 C700 270 780 270 830 330" fill="none" stroke="{ac}" stroke-width="11" stroke-linecap="round" stroke-dasharray="2 26"/>
<!-- 왼쪽: 수화기 배지 -->
<circle cx="230" cy="400" r="92" fill="url(#b)" stroke="#e67700" stroke-width="8"/>
<path d="M842 408 q-26 26 -6 62 q36 60 96 96 q36 20 62 -6 l18 -20 q8 -10 -2 -18 l-36 -26 q-10 -6 -18 2 l-16 16 q-34 -18 -54 -54 l16 -16 q8 -8 2 -18 l-26 -36 q-8 -10 -18 -2 z" fill="#1c1404" stroke="#ffa94d" stroke-width="9" stroke-linejoin="round" transform="translate(-436,56) scale(.72)"/>
<!-- 오른쪽: 터미널 창 -->
<rect x="700" y="306" width="300" height="196" rx="24" fill="{ac}" opacity=".3" filter="url(#g)"/>
<rect x="700" y="306" width="300" height="196" rx="24" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<path d="M700 356 H1000" stroke="{ac}" stroke-width="6"/>
<circle cx="734" cy="331" r="9" fill="#ffe066"/><circle cx="762" cy="331" r="9" fill="#fcc419"/><circle cx="790" cy="331" r="9" fill="#f59f00"/>
<path d="M744 398 L788 428 L744 458" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="812" y="446" width="92" height="13" rx="6" fill="#ffe066"/>
<!-- 라벨 -->
<text x="230" y="556" text-anchor="middle" font-size="38" font-weight="900" fill="#ffd8a8">밖의 서비스</text>
<text x="850" y="556" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">내 파일과 명령</text>'''
make('th_tue8','/home/claude/out/tue/화_01_썸네일.png','#0d0902','#3a2a06',ac,'반복되는 일','누구에게 맡길까','피클 vs Claude Code 차이',svg,fs=124)
