from thumb import make
ac='#b197fc'
# 핵심 질문: Claude Code가 하면 안 되는 수정을, 일어나기 전에 어떻게 막을까? / 분위기: 구조·원리 / 팔레트: 짙은 남보라 배경 + 바이올렛 / 중심 오브젝트: 위에서 내려온 큰 갈고리가, 폴더로 가던 파일 카드(Edit)를 문 앞에서 걸어 세운 모습
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter>
<linearGradient id="hk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e5dbff"/><stop offset="1" stop-color="#9775fa"/></linearGradient>
<linearGradient id="cd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3f0ff"/><stop offset="1" stop-color="#d0bfff"/></linearGradient>
<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2a6b"/><stop offset="1" stop-color="#241843"/></linearGradient></defs>
<!-- 가던 길 (점선) -->
<path d="M50 420 L190 420" stroke="#5f3dc4" stroke-width="9" stroke-dasharray="3 26" stroke-linecap="round"/>
<path d="M650 392 L760 392" stroke="#3b2a6b" stroke-width="9" stroke-dasharray="3 26" stroke-linecap="round"/>
<!-- 오른쪽: 닫힌 폴더 -->
<path d="M770 236 Q770 212 794 212 L880 212 L912 246 L996 246 Q1020 246 1020 270 L1020 474 Q1020 498 996 498 L794 498 Q770 498 770 474 Z" fill="url(#fd)" stroke="#5f3dc4" stroke-width="5"/>
<rect x="862" y="352" width="66" height="56" rx="10" fill="#5f3dc4"/><path d="M874 352 L874 334 Q874 312 895 312 Q916 312 916 334 L916 352" stroke="#5f3dc4" stroke-width="10" fill="none"/>
<!-- 걸린 파일 카드 -->
<g transform="rotate(-9 301 401)">
<rect x="206" y="286" width="190" height="230" rx="18" fill="{ac}" opacity=".35" filter="url(#g)"/>
<path d="M206 304 Q206 286 224 286 L348 286 L396 334 L396 498 Q396 516 378 516 L224 516 Q206 516 206 498 Z" fill="url(#cd)"/>
<path d="M348 286 L348 334 L396 334 Z" fill="#b197fc"/>
<text x="286" y="446" text-anchor="middle" font-size="58" font-weight="900" fill="#2a1c52">Edit</text>
<rect x="232" y="470" width="134" height="11" rx="5.5" fill="#b197fc"/><rect x="232" y="491" width="90" height="11" rx="5.5" fill="#b197fc"/>
</g>
<!-- 갈고리 (카드 위로 지나간다) -->
<path d="M560 -10 L560 290 Q560 410 452 410 Q352 410 352 322" stroke="{ac}" stroke-width="54" fill="none" stroke-linecap="round" opacity=".45" filter="url(#g)"/>
<path d="M560 -10 L560 290 Q560 410 452 410 Q352 410 352 322" stroke="#0c0817" stroke-width="46" fill="none" stroke-linecap="round" opacity=".55"/>
<path d="M560 -10 L560 290 Q560 410 452 410 Q352 410 352 322" stroke="url(#hk)" stroke-width="34" fill="none" stroke-linecap="round"/>
<text x="600" y="150" font-size="42" font-weight="900" fill="#e5dbff">PreToolUse</text>
<!-- 종료 코드 표시 -->
<rect x="604" y="330" width="150" height="62" rx="16" fill="#1a1230" stroke="{ac}" stroke-width="5"/>
<text x="679" y="374" text-anchor="middle" font-size="36" font-weight="700" fill="#e5dbff" font-family="DejaVu Sans Mono">exit 2</text>'''
make('th_fri5','/home/claude/out/fri/금_01_썸네일.png','#0c0817','#2f1f66',ac,'고치기 전에 막는다','PreToolUse 훅','hooks 사용법과 permissions.deny와의 차이',svg,fs=108)
