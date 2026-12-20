from thumb import make
ac='#ff6b6b'
# 핵심 질문: 같은 모델이 어디서는 잘하고 어디서는 뒤지나? / 분위기: 대비 / 팔레트: 짙은 적갈색 배경 + 코랄 레드 / 중심 오브젝트: 왼쪽의 모델 상자에서 길이 둘로 갈라져 위쪽은 체크 표시, 아래쪽은 내려가는 화살표로 이어진다(갈림)
svg=f'''<defs><filter id="g" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a1c1c"/><stop offset="1" stop-color="#220c0c"/></linearGradient></defs>
<!-- 왼쪽: 모델 상자 -->
<rect x="64" y="190" width="264" height="214" rx="34" fill="{ac}" opacity=".32" filter="url(#g)"/>
<rect x="64" y="190" width="264" height="214" rx="34" fill="url(#b)" stroke="{ac}" stroke-width="8"/>
<text x="196" y="328" text-anchor="middle" font-size="92" font-weight="900" fill="#fff">Jev</text>
<!-- 갈라지는 두 길 -->
<path d="M338 262 C440 262 430 140 540 140" fill="none" stroke="{ac}" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 24"/>
<path d="M338 332 C440 332 430 454 540 454" fill="none" stroke="#c92a2a" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 24"/>
<!-- 위: 잘하는 쪽 -->
<circle cx="640" cy="140" r="84" fill="{ac}" opacity=".35" filter="url(#g)"/>
<circle cx="640" cy="140" r="78" fill="{ac}"/>
<path d="M602 142 L630 172 L682 112" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
<!-- 아래: 뒤지는 쪽 -->
<circle cx="640" cy="454" r="78" fill="#2a1010" stroke="#c92a2a" stroke-width="8"/>
<path d="M640 414 V490 M606 458 L640 494 L674 458" fill="none" stroke="#ffa8a8" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
<!-- 라벨 -->
<text x="752" y="156" font-size="44" font-weight="900" fill="#fff">읽어 내는 판정</text>
<text x="752" y="470" font-size="44" font-weight="900" fill="#ffc9c9">끌어내는 판정</text>'''
make('th_thu8','/home/claude/out/thu/목_01_썸네일.png','#140707','#4a1515',ac,'Jev 성적표,','어디서 갈렸나','독립 평가 세 건으로 본 강점과 약점',svg,fs=124)
