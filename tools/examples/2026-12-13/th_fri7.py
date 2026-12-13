from thumb import make
ac='#748ffc'
# 핵심 질문: MCP 서버를 많이 연결하면 대화 전부터 컨텍스트가 차는가? / 분위기: 구조·원리 / 팔레트: 짙은 남색 배경 + 인디고 / 중심 오브젝트: 가로로 긴 컨텍스트 칸. 안에는 작은 이름표 몇 개만 있고, 큰 정의 블록들은 칸 밖에서 기다린다. 그 가운데 하나만 빛나며 칸으로 들어간다
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="22"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f2752"/><stop offset="1" stop-color="#10142c"/></linearGradient></defs>
<!-- 컨텍스트 칸 -->
<rect x="70" y="250" width="940" height="170" rx="30" fill="url(#b)" stroke="{ac}" stroke-width="7"/>
<!-- 칸 안의 작은 이름표 -->
<rect x="108" y="300" width="120" height="34" rx="17" fill="#91a7ff"/><rect x="246" y="300" width="96" height="34" rx="17" fill="#91a7ff"/><rect x="360" y="300" width="132" height="34" rx="17" fill="#91a7ff"/>
<rect x="108" y="352" width="100" height="34" rx="17" fill="#5c7cfa"/><rect x="226" y="352" width="140" height="34" rx="17" fill="#5c7cfa"/>
<!-- 칸 밖에서 기다리는 정의 블록 -->
<rect x="150" y="40" width="150" height="150" rx="22" fill="#161b3a" stroke="#2f3c7e" stroke-width="6"/><rect x="176" y="72" width="98" height="14" rx="7" fill="#2f3c7e"/><rect x="176" y="100" width="76" height="14" rx="7" fill="#2f3c7e"/><rect x="176" y="128" width="88" height="14" rx="7" fill="#2f3c7e"/>
<rect x="340" y="40" width="150" height="150" rx="22" fill="#161b3a" stroke="#2f3c7e" stroke-width="6"/><rect x="366" y="72" width="98" height="14" rx="7" fill="#2f3c7e"/><rect x="366" y="100" width="76" height="14" rx="7" fill="#2f3c7e"/><rect x="366" y="128" width="88" height="14" rx="7" fill="#2f3c7e"/>
<!-- 필요해진 하나만 들어간다 -->
<rect x="700" y="40" width="150" height="150" rx="22" fill="{ac}" opacity=".4" filter="url(#g)"/>
<rect x="700" y="40" width="150" height="150" rx="22" fill="#1f2752" stroke="{ac}" stroke-width="7"/><rect x="726" y="72" width="98" height="14" rx="7" fill="#fff"/><rect x="726" y="100" width="76" height="14" rx="7" fill="#bac8ff"/><rect x="726" y="128" width="88" height="14" rx="7" fill="#bac8ff"/>
<path d="M775 204 V268" stroke="{ac}" stroke-width="11" stroke-linecap="round"/><path d="M749 250 L775 284 L801 250" fill="none" stroke="{ac}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
<!-- 라벨 -->
<text x="300" y="480" text-anchor="middle" font-size="38" font-weight="900" fill="#bac8ff">이름만 먼저</text>
<text x="775" y="480" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">정의는 필요할 때</text>'''
make('th_fri7','/home/claude/out/fri/금_01_썸네일.png','#070917','#1f2752',ac,'MCP를 많이 달면','컨텍스트가 찰까','Claude Code MCP Tool Search',svg,fs=112)
