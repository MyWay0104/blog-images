from thumb import make
ac='#f06595'
# 핵심 질문: GPT는 왜 인코더 없이 디코더만 쓰는가? / 분위기: 비교·대비 / 팔레트: 짙은 자주 배경 + 분홍 / 중심 오브젝트: 탑 두 개(점선으로 흐린 인코더, 빛나는 디코더)와 아래쪽 삼각형만 칠해진 5x5 표(causal mask)
cells=''
for i in range(5):
    for j in range(5):
        x=706+j*60; y=96+i*60
        if j<=i:
            cells+=f'<rect x="{x}" y="{y}" width="52" height="52" rx="10" fill="{ac}" opacity="{1 if j==i else .72}"/>'
        else:
            cells+=f'<rect x="{x+2}" y="{y+2}" width="48" height="48" rx="9" fill="none" stroke="#8a2f55" stroke-width="4" stroke-dasharray="6 8"/>'
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5c1a3a"/><stop offset="1" stop-color="#2b0f1c"/></linearGradient></defs>
<!-- 인코더: 점선, 흐리게 -->
<rect x="84" y="80" width="230" height="330" rx="32" fill="none" stroke="#a33a63" stroke-width="6" stroke-dasharray="16 14" opacity=".8"/>
<rect x="116" y="112" width="166" height="74" rx="16" fill="#4a1730" opacity=".8"/><rect x="116" y="208" width="166" height="74" rx="16" fill="#4a1730" opacity=".8"/><rect x="116" y="304" width="166" height="74" rx="16" fill="#4a1730" opacity=".8"/>
<!-- 디코더: 빛나게 -->
<rect x="364" y="80" width="230" height="330" rx="32" fill="{ac}" opacity=".3" filter="url(#g)"/>
<rect x="364" y="80" width="230" height="330" rx="32" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<rect x="396" y="112" width="166" height="74" rx="16" fill="#faa2c1"/><rect x="396" y="208" width="166" height="74" rx="16" fill="#f06595"/><rect x="396" y="304" width="166" height="74" rx="16" fill="#c2255c"/>
<!-- causal mask: 아래쪽 삼각형 -->
{cells}
<!-- 라벨 -->
<text x="199" y="478" text-anchor="middle" font-size="44" font-weight="900" fill="#c98aa3">인코더</text>
<text x="479" y="478" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">디코더</text>
<text x="852" y="478" text-anchor="middle" font-size="42" font-weight="900" fill="#fff">causal mask</text>'''
make('th_tue9','/home/claude/out/tue/화_01_썸네일.png','#1a0710','#5c1a3a',ac,'GPT는 왜','디코더만 쓸까','인코더를 뺀 이유와 causal mask',svg,fs=132)
