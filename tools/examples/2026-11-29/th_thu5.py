from thumb import make
ac='#ff922b'
# 핵심 질문: 529 Overloaded가 떴을 때 내 코드를 고쳐야 할까? / 분위기: 디버깅·추적 / 팔레트: 짙은 갈색 배경 + 오렌지 / 중심 오브젝트: 용량 칸이 전부 켜진 서버 한 대와, 그 앞에서 막혀 되돌아가는 내 요청 화살표
bars=''.join(f'<rect x="{515+i*46}" y="268" width="36" height="150" rx="8" fill="url(#hot)"/>' for i in range(10))
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="sv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2208"/><stop offset="1" stop-color="#211307"/></linearGradient>
<linearGradient id="hot" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d9480f"/><stop offset="1" stop-color="#ffc078"/></linearGradient></defs>
<!-- 서버 한 대 -->
<rect x="470" y="34" width="540" height="500" rx="34" fill="{ac}" opacity=".30" filter="url(#g)"/>
<rect x="470" y="34" width="540" height="500" rx="34" fill="url(#sv)" stroke="{ac}" stroke-width="6"/>
<rect x="510" y="72" width="460" height="156" rx="20" fill="#120a04" stroke="#5c3a12" stroke-width="4"/>
<text x="740" y="196" text-anchor="middle" font-size="128" font-weight="700" fill="{ac}" opacity=".55" filter="url(#g)" font-family="DejaVu Sans Mono">529</text>
<text x="740" y="196" text-anchor="middle" font-size="128" font-weight="700" fill="#ffd8a8" font-family="DejaVu Sans Mono">529</text>
{bars}
<text x="740" y="494" text-anchor="middle" font-size="46" font-weight="900" fill="#ffe8cc">가득 참</text>
<!-- 내 요청: 서버 앞에서 막혀 되돌아간다 -->
<text x="70" y="236" font-size="46" font-weight="900" fill="#ffe8cc">내 요청</text>
<path d="M70 292 L372 292" stroke="#ffe8cc" stroke-width="14" stroke-linecap="round"/>
<path d="M334 254 L378 292 L334 330" stroke="#ffe8cc" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="414" y="216" width="18" height="152" rx="9" fill="{ac}"/>
<path d="M372 356 Q236 446 104 388" stroke="{ac}" stroke-width="11" fill="none" stroke-dasharray="3 24" stroke-linecap="round"/>
<path d="M142 358 L98 386 L140 418" stroke="{ac}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'''
make('th_thu5','/home/claude/out/thu/목_01_썸네일.png','#120a04','#4a2a08',ac,'529 Overloaded','내 코드 탓일까?','Claude 529 오류의 뜻과 확인 순서',svg,fs=104)
