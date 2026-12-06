from thumb import make
ac='#4dabf7'
# 핵심 질문: Docker는 서버인가, 포장하는 도구인가? / 분위기: 개념 정리 / 팔레트: 짙은 남색 배경 + 블루 / 중심 오브젝트: 설계도 종이에서 층층이 쌓인 상자(이미지)가 나오고, 그 상자에서 돌아가는 상자 둘(컨테이너)이 나오는 모습
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c4a78"/><stop offset="1" stop-color="#0f2740"/></linearGradient></defs>
<!-- 왼쪽: Dockerfile (종이) -->
<path d="M80 80 H 270 L 320 130 V 410 H 80 Z" fill="#0f2238" stroke="#27507d" stroke-width="6" stroke-linejoin="round"/>
<path d="M270 80 V 130 H 320" fill="none" stroke="#27507d" stroke-width="6" stroke-linejoin="round"/>
<rect x="112" y="160" width="90" height="20" rx="10" fill="{ac}"/><rect x="214" y="160" width="74" height="20" rx="10" fill="#27507d"/>
<rect x="112" y="210" width="76" height="20" rx="10" fill="{ac}"/><rect x="200" y="210" width="88" height="20" rx="10" fill="#27507d"/>
<rect x="112" y="260" width="110" height="20" rx="10" fill="{ac}"/><rect x="234" y="260" width="54" height="20" rx="10" fill="#27507d"/>
<rect x="112" y="310" width="64" height="20" rx="10" fill="{ac}"/><rect x="188" y="310" width="100" height="20" rx="10" fill="#27507d"/>
<text x="200" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">Dockerfile</text>
<!-- 화살표 -->
<path d="M346 245 H 404" stroke="{ac}" stroke-width="12" stroke-linecap="round"/><path d="M392 222 L 428 245 L 392 268 Z" fill="{ac}"/>
<!-- 가운데: 이미지 (층층이 쌓인 상자) -->
<circle cx="560" cy="250" r="130" fill="{ac}" opacity=".28" filter="url(#g)"/>
<rect x="452" y="300" width="216" height="84" rx="16" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<rect x="452" y="208" width="216" height="84" rx="16" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<rect x="452" y="116" width="216" height="84" rx="16" fill="url(#b)" stroke="{ac}" stroke-width="6"/>
<rect x="484" y="148" width="120" height="20" rx="10" fill="#a5d8ff"/><rect x="484" y="240" width="150" height="20" rx="10" fill="#74c0fc"/><rect x="484" y="332" width="96" height="20" rx="10" fill="#74c0fc"/>
<text x="560" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#a5d8ff">이미지</text>
<!-- 화살표 -->
<path d="M694 245 H 752" stroke="{ac}" stroke-width="12" stroke-linecap="round"/><path d="M740 222 L 776 245 L 740 268 Z" fill="{ac}"/>
<!-- 오른쪽: 컨테이너 둘 (돌아가는 표시) -->
<rect x="800" y="90" width="200" height="146" rx="20" fill="#0f2238" stroke="{ac}" stroke-width="6"/>
<rect x="800" y="260" width="200" height="146" rx="20" fill="#0f2238" stroke="{ac}" stroke-width="6"/>
<path d="M 932 163 A 32 32 0 1 1 916 135" stroke="{ac}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M908 116 L 934 136 L 904 148 Z" fill="{ac}"/>
<path d="M 932 333 A 32 32 0 1 1 916 305" stroke="{ac}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M908 286 L 934 306 L 904 318 Z" fill="{ac}"/>
<circle cx="836" cy="126" r="10" fill="#74c0fc"/><circle cx="836" cy="296" r="10" fill="#74c0fc"/>
<text x="900" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">컨테이너</text>'''
make('th_wed6','/home/claude/out/wed/수_01_썸네일.png','#070d18','#16385c',ac,'Docker란?','이미지와 컨테이너','Dockerfile에서 실행까지 직접 확인',svg,fs=118)
