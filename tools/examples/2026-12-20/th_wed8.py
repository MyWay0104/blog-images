from thumb import make
ac='#b197fc'
# 핵심 질문: 그림과 소리를 어떻게 코드 한 파일에 담나? / 분위기: 구조·원리 / 팔레트: 짙은 보라 배경 + 바이올렛 / 중심 오브젝트: 가운데의 코드 문서 한 장에서 세 갈래가 나와 그림(산 모양 경로), 글자, 소리(파형)로 이어진다(흐름)
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f2160"/><stop offset="1" stop-color="#150e2b"/></linearGradient></defs>
<!-- 가운데: 코드 문서 -->
<rect x="60" y="60" width="330" height="400" rx="30" fill="{ac}" opacity=".3" filter="url(#g)"/>
<rect x="60" y="60" width="330" height="400" rx="30" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<path d="M150 150 L104 196 L150 242" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M300 150 L346 196 L300 242" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M246 136 L204 256" stroke="#d0bfff" stroke-width="13" stroke-linecap="round"/>
<rect x="104" y="300" width="242" height="16" rx="8" fill="#9775fa"/><rect x="104" y="340" width="180" height="16" rx="8" fill="#7950f2"/><rect x="104" y="380" width="210" height="16" rx="8" fill="#9775fa"/>
<!-- 세 갈래 -->
<path d="M400 150 C470 150 480 96 560 96" fill="none" stroke="{ac}" stroke-width="9" stroke-linecap="round" stroke-dasharray="2 22"/>
<path d="M400 260 H560" fill="none" stroke="{ac}" stroke-width="9" stroke-linecap="round" stroke-dasharray="2 22"/>
<path d="M400 370 C470 370 480 424 560 424" fill="none" stroke="{ac}" stroke-width="9" stroke-linecap="round" stroke-dasharray="2 22"/>
<!-- 그림: 산 모양 경로 -->
<rect x="580" y="30" width="210" height="130" rx="22" fill="url(#b)" stroke="#9775fa" stroke-width="6"/>
<path d="M600 140 L652 76 L690 112 L724 62 L770 140 Z" fill="#b197fc"/><circle cx="752" cy="62" r="13" fill="#e5dbff"/>
<!-- 글자 -->
<rect x="580" y="194" width="210" height="130" rx="22" fill="url(#b)" stroke="#9775fa" stroke-width="6"/>
<text x="685" y="294" text-anchor="middle" font-size="96" font-weight="900" fill="#e5dbff">가</text>
<!-- 소리: 파형 -->
<rect x="580" y="358" width="210" height="130" rx="22" fill="url(#b)" stroke="#9775fa" stroke-width="6"/>
<path d="M606 423 q10 -52 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="#e5dbff" stroke-width="8" stroke-linecap="round"/>
<!-- 라벨 -->
<text x="830" y="110" font-size="40" font-weight="900" fill="#fff">그림</text>
<text x="830" y="274" font-size="40" font-weight="900" fill="#fff">글자</text>
<text x="830" y="438" font-size="40" font-weight="900" fill="#fff">소리</text>'''
make('th_wed8','/home/claude/out/wed/수_01_썸네일.png','#0b0716','#2a1c58',ac,'그림도 소리도','코드로 적는다','Qwen-SVG가 내놓은 방식',svg,fs=124)
