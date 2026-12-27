from thumb import make
ac='#a9e34b'
# 핵심 질문: 내 CSS 변수는 어떻게 Tailwind 클래스가 되는가? / 분위기: 연결·흐름 / 팔레트: 짙은 녹색 배경 + 라임 / 중심 오브젝트: 왼쪽의 변수 막대 셋과 오른쪽의 클래스 막대 셋을 가운데의 빛나는 번역표가 선으로 잇는다
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f4a12"/><stop offset="1" stop-color="#16240a"/></linearGradient></defs>
<!-- 왼쪽: 변수 막대 -->
<rect x="70" y="120" width="250" height="70" rx="20" fill="url(#b)" stroke="#74a12e" stroke-width="6"/>
<rect x="70" y="220" width="250" height="70" rx="20" fill="url(#b)" stroke="#74a12e" stroke-width="6"/>
<rect x="70" y="320" width="250" height="70" rx="20" fill="url(#b)" stroke="#74a12e" stroke-width="6"/>
<circle cx="112" cy="155" r="16" fill="#d8f5a2"/><circle cx="112" cy="255" r="16" fill="#a9e34b"/><circle cx="112" cy="355" r="16" fill="#74b816"/>
<path d="M146 155 H280 M146 255 H250 M146 355 H270" stroke="#c0eb75" stroke-width="10" stroke-linecap="round"/>
<!-- 가운데: 번역표 -->
<rect x="440" y="96" width="200" height="318" rx="30" fill="{ac}" opacity=".3" filter="url(#g)"/>
<rect x="440" y="96" width="200" height="318" rx="30" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<path d="M540 126 V384" stroke="#74a12e" stroke-width="5" stroke-dasharray="6 12" stroke-linecap="round"/>
<path d="M468 155 H516 M564 155 H612 M468 255 H516 M564 255 H612 M468 355 H516 M564 355 H612" stroke="#e9fac8" stroke-width="12" stroke-linecap="round"/>
<!-- 연결선 -->
<path d="M320 155 H440 M320 255 H440 M320 355 H440 M640 155 H760 M640 255 H760 M640 355 H760" stroke="{ac}" stroke-width="7" stroke-linecap="round"/>
<!-- 오른쪽: 클래스 막대 -->
<rect x="760" y="120" width="250" height="70" rx="35" fill="#d8f5a2"/>
<rect x="760" y="220" width="250" height="70" rx="35" fill="#a9e34b"/>
<rect x="760" y="320" width="250" height="70" rx="35" fill="#74b816"/>
<!-- 라벨 -->
<text x="195" y="476" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">변수</text>
<text x="540" y="476" text-anchor="middle" font-size="40" font-weight="900" fill="{ac}">@theme inline</text>
<text x="885" y="476" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">클래스</text>'''
make('th_thu9','/home/claude/out/thu/목_01_썸네일.png','#0f1a05','#2f4a12',ac,'@theme inline이란','변수를 클래스로 잇기','Tailwind CSS v4 · --primary → bg-primary',svg,fs=100)
