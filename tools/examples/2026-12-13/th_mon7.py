from thumb import make
ac='#3bc9db'
# 핵심 질문: 파일 맨 아래의 if __name__ == "__main__": 한 줄은 무엇을 가르는가? / 분위기: 구조·원리 / 팔레트: 짙은 청록 배경 + 시안 / 중심 오브젝트: 파일 한 장. 아래 구역만 빛나고, 직접 실행한 쪽의 화살표만 그 구역에 닿는다
svg=f'''<defs><filter id="g" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="24"/></filter>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#12424b"/><stop offset="1" stop-color="#0a2227"/></linearGradient></defs>
<!-- 파일 한 장 -->
<rect x="360" y="34" width="380" height="452" rx="26" fill="url(#b)" stroke="#1c5c66" stroke-width="6"/>
<!-- 위 구역: 함수 정의 (어두운 줄) -->
<rect x="400" y="78" width="210" height="20" rx="10" fill="#2a7682"/><rect x="430" y="116" width="250" height="20" rx="10" fill="#1c5c66"/>
<rect x="430" y="154" width="170" height="20" rx="10" fill="#1c5c66"/><rect x="400" y="206" width="180" height="20" rx="10" fill="#2a7682"/>
<rect x="430" y="244" width="230" height="20" rx="10" fill="#1c5c66"/>
<!-- 경계선 -->
<path d="M360 300 H740" stroke="{ac}" stroke-width="5" stroke-dasharray="14 12"/>
<!-- 아래 구역: 빛나는 블록 -->
<rect x="384" y="324" width="332" height="138" rx="18" fill="{ac}" opacity=".34" filter="url(#g)"/>
<rect x="384" y="324" width="332" height="138" rx="18" fill="#0f4d59" stroke="{ac}" stroke-width="6"/>
<text x="550" y="406" text-anchor="middle" font-size="40" font-weight="900" fill="#fff" font-family="DejaVu Sans Mono">__main__</text>
<!-- 왼쪽: 직접 실행 (아래 구역까지 닿는다) -->
<circle cx="150" cy="392" r="62" fill="#0f4d59" stroke="{ac}" stroke-width="7"/><path d="M130 358 L 186 392 L 130 426 Z" fill="{ac}"/>
<path d="M222 392 H340" stroke="{ac}" stroke-width="12" stroke-linecap="round"/><path d="M322 364 L 374 392 L 322 420 Z" fill="{ac}"/>
<text x="150" y="506" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">직접 실행</text>
<!-- 오른쪽: import (위 구역에만 닿는다) -->
<rect x="842" y="118" width="170" height="104" rx="20" fill="#0a2227" stroke="#2a7682" stroke-width="6"/>
<rect x="868" y="146" width="118" height="16" rx="8" fill="#2a7682"/><rect x="868" y="178" width="80" height="16" rx="8" fill="#1c5c66"/>
<path d="M830 170 H772" stroke="#66d9e8" stroke-width="10" stroke-linecap="round"/><path d="M788 146 L 746 170 L 788 194 Z" fill="#66d9e8"/>
<text x="927" y="276" text-anchor="middle" font-size="34" font-weight="900" fill="#99e9f2">import</text>'''
make('th_mon7','/home/claude/out/mon/월_01_썸네일.png','#041013','#0c3a43',ac,'Python 맨 아래','그 한 줄의 뜻','if __name__ == "__main__" 과 닮은 이름 셋',svg,fs=116)
