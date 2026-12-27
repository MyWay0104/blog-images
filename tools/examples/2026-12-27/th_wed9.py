from thumb import make
ac='#748ffc'
# 핵심 질문: 고른 테마를 내 프로젝트에 어떻게 가져오는가? / 분위기: 흐름·과정 / 팔레트: 짙은 남색 배경 + 인디고 / 중심 오브젝트: 색 견본 판 → 코드 창 → 카드 한 장으로 이어지는 세 단계
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22307a"/><stop offset="1" stop-color="#0f1533"/></linearGradient></defs>
<!-- 1: 색 견본 판 -->
<rect x="70" y="110" width="260" height="290" rx="30" fill="url(#b)" stroke="#4c5fd0" stroke-width="7"/>
<circle cx="145" cy="190" r="38" fill="#dbe4ff"/><circle cx="255" cy="190" r="38" fill="#91a7ff"/>
<circle cx="145" cy="310" r="38" fill="#5c7cfa"/><circle cx="255" cy="310" r="38" fill="#3b4fc4"/>
<!-- 화살표 -->
<path d="M352 255 H398 M382 237 L400 255 L382 273" fill="none" stroke="#bac8ff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<!-- 2: 코드 창 -->
<rect x="420" y="110" width="270" height="290" rx="30" fill="{ac}" opacity=".3" filter="url(#g)"/>
<rect x="420" y="110" width="270" height="290" rx="30" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<circle cx="456" cy="146" r="8" fill="#91a7ff"/><circle cx="482" cy="146" r="8" fill="#5c7cfa"/><circle cx="508" cy="146" r="8" fill="#3b4fc4"/>
<path d="M456 200 H580 M476 240 H640 M476 280 H610 M476 320 H650 M456 360 H520" stroke="#dbe4ff" stroke-width="12" stroke-linecap="round"/>
<path d="M476 240 H520 M476 280 H520 M476 320 H520" stroke="{ac}" stroke-width="12" stroke-linecap="round"/>
<!-- 화살표 -->
<path d="M712 255 H758 M742 237 L760 255 L742 273" fill="none" stroke="#bac8ff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<!-- 3: 카드 -->
<rect x="780" y="110" width="230" height="290" rx="30" fill="#edf2ff"/>
<path d="M812 164 H930 M812 204 H976 M812 240 H950" stroke="#3b4fc4" stroke-width="12" stroke-linecap="round"/>
<rect x="812" y="300" width="166" height="62" rx="16" fill="{ac}"/>
<!-- 라벨 -->
<text x="200" y="476" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">고르기</text>
<text x="555" y="476" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">코드</text>
<text x="895" y="476" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">적용</text>'''
make('th_wed9','/home/claude/out/wed/수_01_썸네일.png','#0b1026','#22307a',ac,'tweakcn 사용법','테마를 코드로 가져오기','Tailwind CSS · shadcn/ui 테마 적용',svg,fs=100)
