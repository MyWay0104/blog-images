from thumb import make
ac='#51cf66'
# 핵심 질문: 피클은 어디서 내 일을 대신하나? / 분위기: 구조·원리 / 팔레트: 짙은 녹색 배경 + 그린 / 중심 오브젝트: 왼쪽의 휴대폰에서 나온 부탁이 떨어져 있는 브라우저 창으로 건너가고, 그 창에서 수화기가 나온다(크기 차이와 흐름)
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#143d22"/><stop offset="1" stop-color="#0a1d11"/></linearGradient></defs>
<!-- 휴대폰 -->
<rect x="96" y="70" width="210" height="380" rx="38" fill="url(#b)" stroke="#2f9e44" stroke-width="7"/>
<rect x="166" y="92" width="70" height="12" rx="6" fill="#2f9e44"/>
<rect x="124" y="150" width="154" height="46" rx="23" fill="#2b8a3e"/><rect x="124" y="212" width="110" height="46" rx="23" fill="#2b8a3e"/>
<rect x="150" y="300" width="128" height="52" rx="26" fill="{ac}"/>
<!-- 건너가는 흐름 -->
<path d="M330 326 C420 326 420 230 520 230" fill="none" stroke="{ac}" stroke-width="11" stroke-linecap="round" stroke-dasharray="2 26"/>
<path d="M500 204 L536 230 L500 256" fill="none" stroke="{ac}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
<!-- 브라우저 창 -->
<rect x="560" y="60" width="430" height="300" rx="30" fill="{ac}" opacity=".32" filter="url(#g)"/>
<rect x="560" y="60" width="430" height="300" rx="30" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<path d="M560 126 H990" stroke="{ac}" stroke-width="6"/>
<circle cx="602" cy="94" r="11" fill="#8ce99a"/><circle cx="638" cy="94" r="11" fill="#69db7c"/><circle cx="674" cy="94" r="11" fill="#40c057"/>
<rect x="602" y="162" width="250" height="24" rx="12" fill="#b2f2bb"/><rect x="602" y="206" width="180" height="24" rx="12" fill="#69db7c"/>
<rect x="602" y="268" width="150" height="54" rx="27" fill="{ac}"/>
<path d="M800 236 L800 298 L818 282 L832 312 L846 306 L832 276 L856 274 Z" fill="#fff"/>
<!-- 수화기 배지 -->
<circle cx="952" cy="356" r="84" fill="{ac}" opacity=".35" filter="url(#g)"/><circle cx="952" cy="356" r="80" fill="#0a1d11" stroke="{ac}" stroke-width="8"/>
<path d="M842 408 q-26 26 -6 62 q36 60 96 96 q36 20 62 -6 l18 -20 q8 -10 -2 -18 l-36 -26 q-10 -6 -18 2 l-16 16 q-34 -18 -54 -54 l16 -16 q8 -8 2 -18 l-26 -36 q-8 -10 -18 -2 z" fill="#0a1d11" stroke="{ac}" stroke-width="8" stroke-linejoin="round" transform="translate(288,12) scale(.7)"/>
<!-- 라벨 -->
<text x="201" y="512" text-anchor="middle" font-size="38" font-weight="900" fill="#b2f2bb">내 휴대폰</text>
<text x="775" y="512" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">피클의 브라우저와 전화</text>'''
make('th_mon8','/home/claude/out/mon/월_01_썸네일.png','#050d08','#12381f',ac,'대신 해 주는 AI','어디서 일할까','피클(Pickle)이 일하는 방식과 금고',svg,fs=118)
