# 터미널 화면 재구성 도우미 (2026-12-06): 실제 실행 출력을 창 여러 개로 나눠 한 장에 담는다
# 사용: from term6 import term;  term('a_03', out_png, [(창 제목, 줄 목록[, 글자 크기]), ...], fs=20)
# 줄 표기: '$ 명령' 은 프롬프트와 명령 색으로, '# 설명' 은 회색으로, '!강조할 줄' 은 노란 배경으로 칠한다. 그 밖의 줄은 출력 그대로.
# 색을 나눠 칠할 때: '!ok 줄' 초록, '!bad 줄' 빨강, '!blue 줄' 파랑 (층이 셋 이상일 때 층마다 다른 색을 쓰려고 2026-12-06에 파랑을 더했다)
import html, subprocess, sys
E = html.escape
CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{background:#fff;font-family:'DejaVu Sans Mono','Noto Sans Mono CJK KR',monospace}
#card{width:1080px;background:#fff;padding:0}
.win{background:#1e1e1e;color:#d4d4d4;border-radius:14px;overflow:hidden;margin-bottom:16px}
.win:last-child{margin-bottom:0}
.bar{height:42px;background:#2d2d2d;display:flex;align-items:center;padding:0 18px;gap:10px;font-family:'Noto Sans CJK KR';font-size:17px;color:#b5b5b5}
.bar i{width:13px;height:13px;border-radius:50%;display:inline-block}
.body{padding:20px 26px 22px;line-height:1.62;white-space:pre}
.p{color:#4ec9b0}.c{color:#dcdcaa}.g{color:#808080}
.hl{background:#4a3f12;color:#ffe066;display:inline-block;border-radius:4px;padding:0 6px;margin-left:-6px}
.ok{background:#173a22;color:#8ce99a;display:inline-block;border-radius:4px;padding:0 6px;margin-left:-6px}
.bad{background:#4a1c1c;color:#ffa8a8;display:inline-block;border-radius:4px;padding:0 6px;margin-left:-6px}
.blue{background:#12324a;color:#a5d8ff;display:inline-block;border-radius:4px;padding:0 6px;margin-left:-6px}
'''
def _line(s):
    if s.startswith('$ '): return '<span class="p">$</span> <span class="c">' + E(s[2:]) + '</span>'
    if s.startswith('# '): return '<span class="g">' + E(s) + '</span>'
    if s.startswith('!ok '): return '<span class="ok">' + E(s[4:]) + '</span>'
    if s.startswith('!bad '): return '<span class="bad">' + E(s[5:]) + '</span>'
    if s.startswith('!blue '): return '<span class="blue">' + E(s[6:]) + '</span>'
    if s.startswith('!'): return '<span class="hl">' + E(s[1:]) + '</span>'
    return E(s)
def term(name, out, wins, fs=20):
    parts = []
    for w in wins:
        title, lines = w[0], w[1]
        wfs = w[2] if len(w) > 2 else fs   # 창마다 글자 크기를 따로 줄 수 있다 (긴 표 출력용)
        body = '\n'.join(_line(x) for x in lines)
        parts.append(f'<div class="win"><div class="bar"><i style="background:#ff5f56"></i><i style="background:#ffbd2e"></i><i style="background:#27c93f"></i><span style="margin-left:8px">{E(title)}</span></div><div class="body" style="font-size:{wfs}px">{body}</div></div>')
    doc = '<html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body><div id="card">' + ''.join(parts) + '</div></body></html>'
    open(name + '.html', 'w', encoding='utf-8').write(doc)
    subprocess.run([sys.executable, 'shot.py', name + '.html', out, '1080'], check=True)
