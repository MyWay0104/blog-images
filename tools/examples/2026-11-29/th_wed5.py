from thumb import make
ac='#4dabf7'
# 핵심 질문: 설치할 때 쓴 이름으로 import하면 왜 안 될까? / 분위기: 의문·빈틈 / 팔레트: 짙은 남색 배경 + 블루 / 중심 오브젝트: 겉 라벨에 하이픈 이름이 붙은 상자와, 그 안에서 나온 언더스코어 이름의 폴더 — 겉 이름과 속 이름이 다르다
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter>
<linearGradient id="bx" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c3a66"/><stop offset="1" stop-color="#10223f"/></linearGradient>
<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#74c0fc"/><stop offset="1" stop-color="#339af0"/></linearGradient></defs>
<!-- 왼쪽: 상자 -->
<path d="M70 190 L260 120 L450 190 L260 258 Z" fill="#234a80" stroke="#3b6fb5" stroke-width="5" stroke-linejoin="round"/>
<path d="M70 190 L70 400 L260 470 L260 258 Z" fill="url(#bx)" stroke="#3b6fb5" stroke-width="5" stroke-linejoin="round"/>
<path d="M450 190 L450 400 L260 470 L260 258 Z" fill="#132a4d" stroke="#3b6fb5" stroke-width="5" stroke-linejoin="round"/>
<path d="M165 155 L355 224 L355 268" stroke="#74c0fc" stroke-width="14" fill="none" opacity=".55"/>
<rect x="36" y="300" width="448" height="74" rx="14" fill="#0a1220" stroke="#a5d8ff" stroke-width="4"/>
<text x="260" y="350" text-anchor="middle" font-size="38" font-weight="700" fill="#e7f5ff" font-family="DejaVu Sans Mono">langchain-openai</text>
<!-- 가운데: 같지 않다 -->
<text x="540" y="318" text-anchor="middle" font-size="120" font-weight="900" fill="{ac}">≠</text>
<!-- 오른쪽: 폴더 -->
<rect x="610" y="150" width="400" height="320" rx="30" fill="{ac}" opacity=".35" filter="url(#g)"/>
<path d="M620 190 Q620 164 646 164 L760 164 L796 204 L984 204 Q1010 204 1010 230 L1010 440 Q1010 466 984 466 L646 466 Q620 466 620 440 Z" fill="url(#fd)"/>
<path d="M620 250 L1010 250 L1010 440 Q1010 466 984 466 L646 466 Q620 466 620 440 Z" fill="#4dabf7"/>
<rect x="590" y="312" width="448" height="74" rx="14" fill="#0a1220" stroke="#a5d8ff" stroke-width="4"/>
<text x="814" y="362" text-anchor="middle" font-size="38" font-weight="700" fill="#e7f5ff" font-family="DejaVu Sans Mono">langchain_openai</text>'''
make('th_wed5','/home/claude/out/wed/수_01_썸네일.png','#080f1c','#16335e',ac,'설치한 이름으로','import가 안 된다','pip install 이름과 import 이름이 다른 이유',svg,fs=104)
