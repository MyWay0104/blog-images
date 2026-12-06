from thumb import make
ac='#b197fc'
# 핵심 질문: Pod가 3개면 3명만 쓸 수 있을까? / 분위기: 제품 비교·오해 풀기 / 팔레트: 짙은 보라 배경 + 바이올렛 / 중심 오브젝트: 사용자 점 다섯 개에서 나온 선이 가운데 고리(Service)에 모였다가 Pod 상자 셋으로 갈라지는 모습
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b2d6b"/><stop offset="1" stop-color="#1d1630"/></linearGradient></defs>
<!-- 왼쪽: 사용자 다섯 -->
<g fill="#d0bfff">
<circle cx="130" cy="88" r="24"/><circle cx="130" cy="168" r="24"/><circle cx="130" cy="248" r="24"/><circle cx="130" cy="328" r="24"/><circle cx="130" cy="408" r="24"/></g>
<g stroke="#7c5fd1" stroke-width="7" fill="none" stroke-linecap="round" opacity=".9">
<path d="M158 88 C 300 88, 330 248, 452 248"/><path d="M158 168 C 280 168, 340 248, 452 248"/><path d="M158 248 H 452"/><path d="M158 328 C 280 328, 340 248, 452 248"/><path d="M158 408 C 300 408, 330 248, 452 248"/></g>
<!-- 가운데: Service 고리 -->
<circle cx="520" cy="248" r="110" fill="{ac}" opacity=".3" filter="url(#g)"/>
<circle cx="520" cy="248" r="66" fill="#1d1630" stroke="{ac}" stroke-width="10"/>
<circle cx="520" cy="248" r="22" fill="{ac}"/>
<!-- 오른쪽으로 갈라지는 선 -->
<g stroke="{ac}" stroke-width="9" fill="none" stroke-linecap="round">
<path d="M588 228 C 680 200, 700 120, 772 120"/><path d="M590 248 H 772"/><path d="M588 268 C 680 296, 700 376, 772 376"/></g>
<!-- 오른쪽: Pod 셋 -->
<rect x="780" y="64" width="230" height="108" rx="22" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<rect x="780" y="194" width="230" height="108" rx="22" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<rect x="780" y="324" width="230" height="108" rx="22" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<rect x="812" y="96" width="166" height="44" rx="12" fill="#1d1630" stroke="#7c5fd1" stroke-width="4"/>
<rect x="812" y="226" width="166" height="44" rx="12" fill="#1d1630" stroke="#7c5fd1" stroke-width="4"/>
<rect x="812" y="356" width="166" height="44" rx="12" fill="#1d1630" stroke="#7c5fd1" stroke-width="4"/>
<text x="130" y="486" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">사용자 5명</text>
<text x="520" y="486" text-anchor="middle" font-size="32" font-weight="900" fill="#d0bfff">Service</text>
<text x="895" y="486" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">Pod 3개</text>'''
make('th_thu6','/home/claude/out/thu/목_01_썸네일.png','#0c0916','#2e2256',ac,'Pod가 3개면','3명만 쓸까?','Kubernetes Pod와 컨테이너의 차이',svg,fs=118)
