from thumb import make
ac='#ff8787'
# 핵심 질문: SDK는 무엇의 약자이고 API·라이브러리·프레임워크와 어떻게 다른가? / 분위기: 개념 정리 / 팔레트: 짙은 적갈색 배경 + 코랄 레드 / 중심 오브젝트: 아래에서 위로 쌓인 네 층의 계단, 맨 위층이 빛난다
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6b2424"/><stop offset="1" stop-color="#2a1414"/></linearGradient></defs>
<!-- 빛 -->
<circle cx="820" cy="150" r="150" fill="{ac}" opacity=".30" filter="url(#g)"/>
<!-- 계단 네 층 (아래가 넓고 위가 좁다) -->
<rect x="90" y="372" width="900" height="84" rx="18" fill="#2a1414" stroke="#7a2e2e" stroke-width="6"/>
<rect x="290" y="276" width="700" height="84" rx="18" fill="url(#b)" stroke="#b34a4a" stroke-width="6"/>
<rect x="490" y="180" width="500" height="84" rx="18" fill="url(#b)" stroke="#e06666" stroke-width="6"/>
<rect x="690" y="84" width="300" height="84" rx="18" fill="url(#b)" stroke="{ac}" stroke-width="7"/>
<!-- 층마다 줄 표시 -->
<rect x="130" y="404" width="220" height="20" rx="10" fill="#7a2e2e"/><rect x="370" y="404" width="140" height="20" rx="10" fill="#7a2e2e"/>
<rect x="330" y="308" width="200" height="20" rx="10" fill="#b34a4a"/><rect x="550" y="308" width="120" height="20" rx="10" fill="#b34a4a"/>
<rect x="530" y="212" width="180" height="20" rx="10" fill="#e06666"/>
<rect x="730" y="116" width="150" height="20" rx="10" fill="#ffc9c9"/>
<!-- 올라가는 화살표 -->
<path d="M150 330 L 150 150" stroke="{ac}" stroke-width="12" stroke-linecap="round"/><path d="M122 176 L 150 126 L 178 176 Z" fill="{ac}"/>
<text x="150" y="512" text-anchor="middle" font-size="32" font-weight="900" fill="#ffc9c9">저수준</text>
<text x="540" y="512" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">SDK</text>
<text x="840" y="512" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">고수준</text>'''
make('th_fri6','/home/claude/out/fri/금_01_썸네일.png','#120808','#4a1c1c',ac,'SDK란?','API와 무엇이 다를까','라이브러리·프레임워크까지 한 번에 구분',svg,fs=112)
