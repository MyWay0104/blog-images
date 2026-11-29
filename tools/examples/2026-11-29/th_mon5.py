from thumb import make
ac='#51cf66'
# 핵심 질문: HTML을 고칠 때마다 새로고침(F5)을 누르지 않으려면? / 분위기: 설치·따라하기 / 팔레트: 짙은 녹색 배경 + 그린 / 중심 오브젝트: 저장한 코드 창에서 신호가 퍼져 브라우저 창의 새로고침 화살표가 스스로 도는 모습
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="22"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c4a2c"/><stop offset="1" stop-color="#0f2618"/></linearGradient></defs>
<!-- 왼쪽: 코드 창 -->
<rect x="70" y="70" width="360" height="400" rx="26" fill="url(#b)" stroke="#2f7a4a" stroke-width="6"/>
<circle cx="108" cy="108" r="9" fill="#2f7a4a"/><circle cx="138" cy="108" r="9" fill="#2f7a4a"/><circle cx="168" cy="108" r="9" fill="#2f7a4a"/>
<rect x="108" y="158" width="210" height="20" rx="10" fill="#8ce99a"/>
<rect x="138" y="204" width="250" height="20" rx="10" fill="#2f9e58"/>
<rect x="138" y="250" width="190" height="20" rx="10" fill="#2f9e58"/>
<rect x="138" y="296" width="230" height="20" rx="10" fill="{ac}"/>
<rect x="108" y="342" width="150" height="20" rx="10" fill="#8ce99a"/>
<rect x="150" y="396" width="200" height="56" rx="28" fill="#0b1510" stroke="{ac}" stroke-width="5"/>
<text x="250" y="436" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">저장</text>
<!-- 가운데: 퍼지는 신호 -->
<circle cx="540" cy="270" r="20" fill="{ac}"/>
<path d="M500 220 A 64 64 0 0 0 500 320" stroke="{ac}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".55"/>
<path d="M580 220 A 64 64 0 0 1 580 320" stroke="{ac}" stroke-width="12" fill="none" stroke-linecap="round"/>
<path d="M595 197 A 92 92 0 0 1 595 343" stroke="{ac}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".6"/>
<path d="M485 197 A 92 92 0 0 0 485 343" stroke="{ac}" stroke-width="12" fill="none" stroke-linecap="round" opacity=".28"/>
<text x="540" y="436" text-anchor="middle" font-size="34" font-weight="900" fill="#b2f2bb">Go Live</text>
<!-- 오른쪽: 브라우저 창 + 새로고침 -->
<rect x="650" y="70" width="360" height="400" rx="26" fill="#0f2618" stroke="{ac}" stroke-width="6"/>
<rect x="650" y="70" width="360" height="70" rx="26" fill="#1c4a2c"/><rect x="650" y="112" width="360" height="28" fill="#1c4a2c"/>
<rect x="690" y="92" width="280" height="28" rx="14" fill="#0b1510"/>
<circle cx="830" cy="286" r="100" fill="{ac}" opacity=".35" filter="url(#g)"/>
<path d="M 890 286 A 60 60 0 1 1 860 234" stroke="{ac}" stroke-width="20" fill="none" stroke-linecap="round"/>
<path d="M 846 196 L 888 232 L 836 252 Z" fill="{ac}"/>
<text x="830" y="436" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">자동 새로고침</text>'''
make('th_mon5','/home/claude/out/mon/월_01_썸네일.png','#08110c','#1a4a30',ac,'저장만 하면','브라우저가 바뀐다','VS Code Live Server 설치부터 Go Live까지',svg,fs=104)
