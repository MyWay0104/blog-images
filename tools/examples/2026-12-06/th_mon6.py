from thumb import make
ac='#51cf66'
# 핵심 질문: localhost로도 화면이 뜨는데 웹서버는 왜 따로 필요한가? / 분위기: 개념 정리 / 팔레트: 짙은 녹색 배경 + 그린 / 중심 오브젝트: 브라우저 창과 서버 상자가 요청·응답 화살표를 주고받는 모습
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c4a2c"/><stop offset="1" stop-color="#0f2618"/></linearGradient></defs>
<!-- 왼쪽: 브라우저 창 -->
<rect x="70" y="80" width="340" height="330" rx="26" fill="#0f2618" stroke="#2f7a4a" stroke-width="6"/>
<rect x="70" y="80" width="340" height="68" rx="26" fill="#1c4a2c"/><rect x="70" y="120" width="340" height="28" fill="#1c4a2c"/>
<circle cx="106" cy="114" r="9" fill="#2f7a4a"/><circle cx="134" cy="114" r="9" fill="#2f7a4a"/>
<rect x="164" y="100" width="216" height="28" rx="14" fill="#0b1510"/>
<rect x="106" y="186" width="180" height="22" rx="11" fill="#8ce99a"/>
<rect x="106" y="234" width="250" height="18" rx="9" fill="#2f9e58"/>
<rect x="106" y="274" width="210" height="18" rx="9" fill="#2f9e58"/>
<rect x="106" y="314" width="236" height="18" rx="9" fill="#2f9e58"/>
<text x="240" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">브라우저</text>
<!-- 가운데: 요청과 응답 -->
<path d="M440 200 H 620" stroke="{ac}" stroke-width="14" stroke-linecap="round"/>
<path d="M596 170 L 644 200 L 596 230 Z" fill="{ac}"/>
<path d="M640 300 H 460" stroke="#8ce99a" stroke-width="14" stroke-linecap="round" opacity=".75"/>
<path d="M484 270 L 436 300 L 484 330 Z" fill="#8ce99a" opacity=".75"/>
<text x="540" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#b2f2bb">HTTP</text>
<!-- 오른쪽: 서버 상자 -->
<circle cx="840" cy="246" r="150" fill="{ac}" opacity=".28" filter="url(#g)"/>
<rect x="680" y="70" width="320" height="100" rx="22" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<rect x="680" y="194" width="320" height="100" rx="22" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<rect x="680" y="318" width="320" height="100" rx="22" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<circle cx="730" cy="120" r="14" fill="{ac}"/><circle cx="730" cy="244" r="14" fill="{ac}"/><circle cx="730" cy="368" r="14" fill="#2f7a4a"/>
<rect x="770" y="108" width="190" height="24" rx="12" fill="#2f9e58"/>
<rect x="770" y="232" width="150" height="24" rx="12" fill="#2f9e58"/>
<rect x="770" y="356" width="170" height="24" rx="12" fill="#2f7a4a"/>
<text x="840" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">서버</text>'''
make('th_mon6','/home/claude/out/mon/월_01_썸네일.png','#08110c','#1a4a30',ac,'Nginx란?','웹서버가 하는 일','localhost에도 HTTP와 서버가 있다',svg,fs=118)
