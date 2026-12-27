# 수요일(12/30) 글의 터미널 화면: /work/reading-notes-theme 에서 실제로 실행한 merge_tokens.py, build.mjs, check_theme.py 의 출력을 옮긴다 (Python 3.13.18, pydantic 2.13.5, Node.js 22.23.5, Tailwind CSS 4.3.3, Chromium 158, 리눅스, 2026-12-27 실행)
from term6 import term
O='/home/claude/out/wed/'
term('r_12',O+'수_12_터미널_색_토큰만_병합하고_컴파일.png',[
 ('색 토큰만 옮긴다 · merge_tokens.py',[
  '$ python merge_tokens.py globals.css tweakcn-export.css globals.merged.css',
  '!ok [:root] 값을 바꾼 토큰 18개',
  '  넣지 않은 토큰 33개 (내보낸 CSS에만 있음)',
  '    --destructive-foreground, --chart-1, --chart-2 ...',
  '!  건드리지 않은 토큰 1개 (색이 아님)',
  '    --radius',
  '!ok [.dark] 값을 바꾼 토큰 18개',
  '  넣지 않은 토큰 32개 (내보낸 CSS에만 있음)',
  '    --destructive-foreground, --chart-1, --chart-2 ...',
  '  건드리지 않은 토큰 0개 (색이 아님)',
  '    없음',
  'globals.merged.css 에 썼습니다. 줄 수 92 -> 92 (줄 수 유지: True)',
 ]),
 ('세 가지 CSS를 Tailwind로 컴파일한다 · build.mjs',[
  '$ node build.mjs globals.css before',
  'globals.css -> dist/before.css (10746자, 클래스 이름 27개)',
  '$ node build.mjs tweakcn-export.css overwritten',
  'tweakcn-export.css -> dist/overwritten.css (14169자, 클래스 이름 27개)',
  '$ node build.mjs globals.merged.css merged',
  'globals.merged.css -> dist/merged.css (11160자, 클래스 이름 27개)',
 ]),
],fs=20)
term('r_14',O+'수_14_터미널_브라우저에서_읽은_적용값.png',[
 ('브라우저가 실제로 적용한 값을 읽는다 · check_theme.py',[
  '$ python check_theme.py',
  'Chromium 158.0.8127.36',
  '[기존] dist/before.html',
  '  버튼 배경색: oklch(0.205 0 0)',
  '  카드 모서리: 10px',
  '  본문 줄 간격: 30.4px',
  '  인용문 왼쪽 선: 4px',
  '  소제목 이동 여백: 80px',
  '  글꼴: -apple-system (맨 앞의 글꼴 이름)',
  '[통째로 덮어씀] dist/overwritten.html',
  '  버튼 배경색: oklch(0.618 0.0778 65.5444)',
  '!bad   카드 모서리: 4px',
  '!bad   본문 줄 간격: 24px',
  '!bad   인용문 왼쪽 선: 0px',
  '!bad   소제목 이동 여백: 0px',
  '!bad   글꼴: "Libre Baskerville" (맨 앞의 글꼴 이름)',
  '[색 토큰만 병합] dist/merged.html',
  '!ok   버튼 배경색: oklch(0.618 0.0778 65.5444)',
  '!ok   카드 모서리: 10px',
  '!ok   본문 줄 간격: 30.4px',
  '!ok   인용문 왼쪽 선: 4px',
  '!ok   소제목 이동 여백: 80px',
  '!ok   글꼴: -apple-system (맨 앞의 글꼴 이름)',
 ]),
],fs=20)
