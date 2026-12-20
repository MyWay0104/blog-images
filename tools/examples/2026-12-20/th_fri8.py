from thumb import make
ac='#3bc9db'
# 핵심 질문: 네 도구는 같은 일을 두고 고르는 선택지인가? / 분위기: 구조·관계 / 팔레트: 짙은 청록 배경 + 시안 / 중심 오브젝트: 바닥판 하나 위에 블록이 두 줄로 쌓여 있다(층). 왼쪽 줄은 화면과 동작, 오른쪽 줄은 모양과 부품
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f4a57"/><stop offset="1" stop-color="#082229"/></linearGradient></defs>
<!-- 바닥판 -->
<rect x="80" y="486" width="920" height="72" rx="22" fill="url(#b)" stroke="#1098ad" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/>
<text x="540" y="535" text-anchor="middle" font-size="36" font-weight="900" fill="#99e9f2">브라우저</text>
<!-- 왼쪽 줄: 아래 블록(조각), 위 블록(틀) -->
<rect x="110" y="330" width="390" height="136" rx="26" fill="url(#b)" stroke="#15aabf" stroke-width="7"/>
<rect x="150" y="364" width="84" height="68" rx="12" fill="#66d9e8"/><rect x="262" y="364" width="84" height="68" rx="12" fill="#3bc9db"/><rect x="374" y="364" width="84" height="68" rx="12" fill="#1098ad"/>
<rect x="150" y="174" width="310" height="136" rx="26" fill="{ac}" opacity=".3" filter="url(#g)"/>
<rect x="150" y="174" width="310" height="136" rx="26" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<rect x="196" y="206" width="218" height="72" rx="12" fill="none" stroke="#c5f6fa" stroke-width="7"/><path d="M196 230 H414" stroke="#c5f6fa" stroke-width="7"/><circle cx="214" cy="218" r="5" fill="#c5f6fa"/>
<!-- 오른쪽 줄: 아래 블록(붓질), 위 블록(상자) -->
<rect x="580" y="330" width="390" height="136" rx="26" fill="url(#b)" stroke="#15aabf" stroke-width="7"/>
<path d="M626 398 q28 -44 56 0 t56 0 t56 0 t56 0 t56 0" fill="none" stroke="#66d9e8" stroke-width="12" stroke-linecap="round"/>
<rect x="620" y="174" width="310" height="136" rx="26" fill="url(#b)" stroke="#15aabf" stroke-width="7"/>
<rect x="726" y="212" width="98" height="64" rx="10" fill="none" stroke="#c5f6fa" stroke-width="7"/><path d="M775 190 V244 M755 226 L775 246 L795 226" fill="none" stroke="#3bc9db" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<!-- 라벨 -->
<text x="305" y="136" text-anchor="middle" font-size="42" font-weight="900" fill="#fff">화면과 동작</text>
<text x="775" y="136" text-anchor="middle" font-size="42" font-weight="900" fill="#fff">모양과 부품</text>'''
make('th_fri8','/home/claude/out/fri/금_01_썸네일.png','#04151a','#0b4552',ac,'웹 도구 네 가지,','맡는 층이 다르다','Next.js · React · Tailwind CSS · shadcn/ui',svg,fs=118)
