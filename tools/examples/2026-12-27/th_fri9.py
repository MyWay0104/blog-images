from thumb import make
ac='#20c997'
# 핵심 질문: 이 글자색과 바탕색은 충분히 구분되는가, 숫자로 어떻게 확인하나? / 분위기: 측정·판정 / 팔레트: 짙은 청록 배경 + 청록(명도 차이만) / 중심 오브젝트: 가운데의 빛나는 기준선(4.5:1)을 사이에 두고 왼쪽에는 글자가 바탕에 묻히는 카드, 오른쪽에는 글자가 또렷한 카드
# 카드의 색은 실제로 계산해 골랐다: 왼쪽 #12b886 위의 #38d9a9 는 1.42:1, 오른쪽 #073b2f 위의 #e6fcf5 는 11.70:1 (contrast.py)
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="22"/></filter>
<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#20c997"/><stop offset="1" stop-color="#96f2d7"/></linearGradient></defs>
<!-- 왼쪽: 글자가 바탕에 묻히는 카드 -->
<rect x="80" y="52" width="380" height="300" rx="38" fill="#12b886"/>
<text x="270" y="262" text-anchor="middle" font-size="190" font-weight="900" fill="#38d9a9">Aa</text>
<!-- 오른쪽: 글자가 또렷한 카드 -->
<rect x="620" y="52" width="380" height="300" rx="38" fill="{ac}" opacity=".28" filter="url(#g)"/>
<rect x="620" y="52" width="380" height="300" rx="38" fill="#073b2f" stroke="{ac}" stroke-width="8"/>
<text x="810" y="262" text-anchor="middle" font-size="190" font-weight="900" fill="#e6fcf5">Aa</text>
<!-- 가운데: 기준선 -->
<path d="M540 30 V470" stroke="{ac}" stroke-width="18" stroke-linecap="round" opacity=".35" filter="url(#g)"/>
<path d="M540 30 V470" stroke="{ac}" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 22"/>
<!-- 아래: 눈금 막대 -->
<rect x="80" y="500" width="460" height="26" rx="13" fill="#0b5c49"/>
<rect x="540" y="500" width="460" height="26" rx="13" fill="url(#bar)"/>
<circle cx="540" cy="513" r="26" fill="#03241c" stroke="{ac}" stroke-width="8"/>
<!-- 라벨 -->
<text x="270" y="436" text-anchor="middle" font-size="50" font-weight="900" fill="#96f2d7">미달</text>
<text x="540" y="436" text-anchor="middle" font-size="54" font-weight="900" fill="{ac}" stroke="#03241c" stroke-width="14" paint-order="stroke">4.5:1</text>
<text x="810" y="436" text-anchor="middle" font-size="50" font-weight="900" fill="#fff">통과</text>'''
make('th_fri9','/home/claude/out/fri/금_01_썸네일.png','#03241c','#0b5c49',ac,'명암비 4.5:1','계산 방법','WCAG · 테마 색 대비를 숫자로 확인하기',svg,fs=118)
