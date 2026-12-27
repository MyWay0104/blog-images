# 목요일(12/31) 글의 터미널 화면: /work/reading-notes-theme-inline 에서 실제로 실행한 lab.mjs, check_dark.py, font_lab.mjs, check_font.py 의 출력을 옮긴다 (Node.js 22.23.5, Tailwind CSS 4.3.3, Python 3.13.18, Chromium 158, 리눅스, 2026-12-27 실행)
from term6 import term
O='/home/claude/out/thu/'
term('s_05',O+'목_05_터미널_세_가지_CSS가_만드는_클래스.png',[
 ('Tailwind가 만든 CSS를 비교한다 · lab.mjs',[
  '$ node lab.mjs',
  '[연결 없음]',
  '!bad   .bg-primary 규칙: (없음)',
  '  --color-primary 선언: (없음)',
  '[@theme]',
  '!  .bg-primary 규칙: .bg-primary { background-color: var(--color-primary); }',
  '  --color-primary 선언: --color-primary: var(--primary);',
  '[@theme inline]',
  '!ok   .bg-primary 규칙: .bg-primary { background-color: var(--primary); }',
  '  --color-primary 선언: (없음)',
 ]),
],fs=20)
term('s_10',O+'목_10_터미널_dark_안의_버튼_배경색.png',[
 ('브라우저가 계산한 배경색 · check_dark.py',[
  '$ python check_dark.py',
  'Chromium 158.0.8127.36',
  '[연결 없음]',
  '  바깥의 버튼:     rgba(0, 0, 0, 0)',
  '  .dark 안의 버튼: rgba(0, 0, 0, 0)',
  '  html에 .dark를 붙인 뒤 바깥의 버튼: rgba(0, 0, 0, 0)',
  '[@theme]',
  '  바깥의 버튼:     oklch(0.618 0.0778 65.5444)',
  '!bad   .dark 안의 버튼: oklch(0.618 0.0778 65.5444)',
  '  html에 .dark를 붙인 뒤 바깥의 버튼: oklch(0.7264 0.0581 66.6967)',
  '[@theme inline]',
  '  바깥의 버튼:     oklch(0.618 0.0778 65.5444)',
  '!ok   .dark 안의 버튼: oklch(0.7264 0.0581 66.6967)',
  '  html에 .dark를 붙인 뒤 바깥의 버튼: oklch(0.7264 0.0581 66.6967)',
 ]),
],fs=20)
term('s_14',O+'목_14_터미널_글꼴_줄_세_가지.png',[
 ('@theme inline의 글꼴 줄을 바꿔 가며 컴파일한다 · font_lab.mjs',[
  '$ node font_lab.mjs',
  '[:root에 값이 있고 자기 이름으로 연결]',
  '  .font-sans 규칙: .font-sans { font-family: var(--font-sans); }',
  '  --font-sans 선언: --font-sans: var(--font-sans); --font-sans: Lora, serif;',
  '[값은 다른 이름에 있는데 자기 이름으로 연결]',
  '  .font-sans 규칙: .font-sans { font-family: var(--font-sans); }',
  '!bad   --font-sans 선언: --font-sans: var(--font-sans);',
  '[값이 있는 원본 변수로 연결]',
  '!ok   .font-sans 규칙: .font-sans { font-family: var(--font-lora); }',
  '  --font-sans 선언: (없음)',
 ]),
 ('제목에 실제로 쓰인 글꼴 · check_font.py',[
  '$ python check_font.py',
  'Chromium 158.0.8127.36',
  '[:root에 값이 있고 자기 이름으로 연결]',
  '  제목에서 본 --font-sans 값: Lora, serif',
  '  계산된 font-family의 맨 앞: Lora',
  '!ok   실제로 쓰인 글꼴: Lora',
  '[값은 다른 이름에 있는데 자기 이름으로 연결]',
  '!bad   제목에서 본 --font-sans 값: (값 없음)',
  '  계산된 font-family의 맨 앞: -apple-system',
  '!bad   실제로 쓰인 글꼴: Inter',
  '[값이 있는 원본 변수로 연결]',
  '  제목에서 본 --font-sans 값: (값 없음)',
  '  계산된 font-family의 맨 앞: Lora',
  '!ok   실제로 쓰인 글꼴: Lora',
 ]),
],fs=19)
