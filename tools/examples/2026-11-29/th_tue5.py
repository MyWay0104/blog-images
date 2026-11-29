from thumb import make
ac='#f783ac'
# 핵심 질문: Windows에서 캡처한 이미지가 Claude Code 터미널에 왜 안 붙을까? / 분위기: 디버깅·추적 / 팔레트: 짙은 자주 배경 + 핑크 / 중심 오브젝트: 빛나는 Alt, V 키캡 두 개와 그 아래 터미널 입력칸에 들어간 [Image #1] 칩
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdeeb"/><stop offset="1" stop-color="#f783ac"/></linearGradient>
<linearGradient id="k2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c2340"/><stop offset="1" stop-color="#3b1d2c"/></linearGradient></defs>
<!-- 흐린 Ctrl 키 (안 되는 쪽) -->
<rect x="92" y="96" width="250" height="170" rx="26" fill="#2a1420"/>
<rect x="92" y="80" width="250" height="170" rx="26" fill="url(#k2)" stroke="#7a3355" stroke-width="5"/>
<text x="217" y="188" text-anchor="middle" font-size="70" font-weight="900" fill="#9c5a78">Ctrl</text>
<path d="M112 100 L322 230 M322 100 L112 230" stroke="#ff8787" stroke-width="10" stroke-linecap="round" opacity=".85"/>
<!-- 빛나는 Alt + V -->
<rect x="420" y="70" width="280" height="190" rx="30" fill="{ac}" opacity=".5" filter="url(#g)"/>
<rect x="420" y="96" width="280" height="170" rx="26" fill="#c2255c"/>
<rect x="420" y="76" width="280" height="170" rx="26" fill="url(#k)"/>
<text x="560" y="190" text-anchor="middle" font-size="84" font-weight="900" fill="#3b0f24">Alt</text>
<text x="741" y="186" text-anchor="middle" font-size="64" font-weight="900" fill="{ac}">+</text>
<rect x="782" y="70" width="210" height="190" rx="30" fill="{ac}" opacity=".5" filter="url(#g)"/>
<rect x="782" y="96" width="210" height="170" rx="26" fill="#c2255c"/>
<rect x="782" y="76" width="210" height="170" rx="26" fill="url(#k)"/>
<text x="887" y="192" text-anchor="middle" font-size="92" font-weight="900" fill="#3b0f24">V</text>
<!-- 아래: 터미널 입력칸 -->
<path d="M706 276 L706 330" stroke="{ac}" stroke-width="8" stroke-linecap="round"/><path d="M684 314 L706 340 L728 314" stroke="{ac}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="92" y="352" width="900" height="124" rx="26" fill="#1c0d16" stroke="{ac}" stroke-width="6"/>
<text x="136" y="434" font-size="54" font-weight="700" fill="#9c5a78" font-family="DejaVu Sans Mono">&gt;</text>
<rect x="196" y="380" width="372" height="68" rx="14" fill="#3b1d2c" stroke="{ac}" stroke-width="4"/>
<text x="382" y="431" text-anchor="middle" font-size="46" font-weight="700" fill="#ffdeeb" font-family="DejaVu Sans Mono">[Image #1]</text>
<rect x="592" y="386" width="20" height="56" fill="#ffdeeb"/>'''
make('th_tue5','/home/claude/out/tue/화_01_썸네일.png','#150910','#4a1a35',ac,'캡처가 안 붙을 때','Alt+V로 붙인다','Windows에서 Claude Code에 이미지 넣는 법',svg,fs=104)
