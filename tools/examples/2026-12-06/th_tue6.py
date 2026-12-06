from thumb import make
ac='#ffd43b'
# 핵심 질문: FastAPI로 쓴 코드를 실제로 실행하는 것은 누구인가? / 분위기: 제품 비교 / 팔레트: 짙은 갈색 배경 + 노랑 / 중심 오브젝트: 코드 블록(앱)이 플러그로 서버 상자의 소켓에 꽂히는 모습
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a3b0c"/><stop offset="1" stop-color="#231d0c"/></linearGradient></defs>
<!-- 왼쪽: 앱(코드 블록) -->
<rect x="70" y="80" width="330" height="330" rx="28" fill="url(#b)" stroke="#e6ac00" stroke-width="6"/>
<rect x="110" y="130" width="150" height="22" rx="11" fill="#ffe066"/>
<rect x="110" y="178" width="230" height="18" rx="9" fill="#b8860b"/>
<rect x="140" y="218" width="200" height="18" rx="9" fill="#b8860b"/>
<rect x="140" y="258" width="150" height="18" rx="9" fill="#e6ac00"/>
<rect x="110" y="298" width="210" height="18" rx="9" fill="#b8860b"/>
<rect x="110" y="338" width="120" height="18" rx="9" fill="#ffe066"/>
<text x="235" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">FastAPI</text>
<!-- 가운데: 플러그와 케이블 -->
<rect x="400" y="222" width="70" height="46" fill="#e6ac00"/>
<rect x="470" y="196" width="56" height="98" rx="12" fill="#e6ac00"/>
<rect x="526" y="214" width="46" height="18" rx="6" fill="#fff3bf"/>
<rect x="526" y="258" width="46" height="18" rx="6" fill="#fff3bf"/>
<circle cx="600" cy="245" r="70" fill="{ac}" opacity=".35" filter="url(#g)"/>
<text x="540" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#ffe066">ASGI</text>
<!-- 오른쪽: 서버 상자와 소켓 -->
<rect x="610" y="80" width="400" height="330" rx="28" fill="#1c1708" stroke="{ac}" stroke-width="6"/>
<rect x="610" y="190" width="72" height="110" rx="14" fill="#14110a" stroke="{ac}" stroke-width="6"/>
<rect x="628" y="214" width="36" height="18" rx="6" fill="#14110a" stroke="#5c4a12" stroke-width="3"/>
<rect x="628" y="258" width="36" height="18" rx="6" fill="#14110a" stroke="#5c4a12" stroke-width="3"/>
<rect x="730" y="120" width="240" height="70" rx="16" fill="#231d0c" stroke="#5c4a12" stroke-width="4"/>
<rect x="730" y="210" width="240" height="70" rx="16" fill="#231d0c" stroke="#5c4a12" stroke-width="4"/>
<rect x="730" y="300" width="240" height="70" rx="16" fill="#231d0c" stroke="#5c4a12" stroke-width="4"/>
<circle cx="768" cy="155" r="12" fill="{ac}"/><circle cx="768" cy="245" r="12" fill="{ac}"/><circle cx="768" cy="335" r="12" fill="#5c4a12"/>
<rect x="800" y="145" width="140" height="20" rx="10" fill="#b8860b"/>
<rect x="800" y="235" width="110" height="20" rx="10" fill="#b8860b"/>
<rect x="800" y="325" width="130" height="20" rx="10" fill="#5c4a12"/>
<text x="810" y="462" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">uvicorn</text>'''
make('th_tue6','/home/claude/out/tue/화_01_썸네일.png','#100d05','#4a3a08',ac,'FastAPI와 uvicorn','왜 따로 있을까','uvicorn main:app 한 줄에 담긴 구조',svg,fs=100)
