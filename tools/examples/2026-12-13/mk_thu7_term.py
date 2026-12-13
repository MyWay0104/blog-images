# 목요일(12/17) 글의 터미널 화면: /work/reading-notes-toc 에서 실제로 실행한 measure.py 의 출력을 옮긴다 (Playwright로 띄운 Chromium 158.0.8127.36, 화면 390x640). 전체 출력은 measure.out 에 보관
from term6 import term
O='/home/claude/out/thu/'
term('i_07',O+'목_07_터미널_제목이_멈추는_자리.png',[
 ('목차의 "2장 여행"을 누른 뒤, 제목이 화면 위에서 몇 px에 멈췄는지 · measure.py',[
  '$ python3 measure.py',
  'Chromium 158.0.8127.36',
  '!bad [CSS 없음] 제목 위치 0px, 헤더 아래 끝 64px -> 가려짐',
  '!ok [scroll-margin-top: 5rem] 제목 위치 80px, 헤더 아래 끝 64px -> 보임',
  '!ok [scroll-padding-top: 5rem] 제목 위치 80px, 헤더 아래 끝 64px -> 보임',
  '# (사이의 스크롤 줄은 생략)'],17),
 ('링크를 누르지 않고 이동해도 같은 자리에 멈춘다 · scroll-margin-top: 5rem',[
  "![주소에 #ch2를 붙여 열기] {'scrollY': 1124, 'targetTop': 80, 'headerBottom': 64}",
  "![scrollIntoView()] {'scrollY': 1124, 'targetTop': 80, 'headerBottom': 64}"],17)],fs=17)
term('i_08',O+'목_08_터미널_한_번에_가는가_여러_단계로_가는가.png',[
 ('scroll-behavior가 없을 때: 한 번에 간다',[
  '[scroll-margin-top: 5rem] 제목 위치 80px, 헤더 아래 끝 64px -> 보임',
  "!    스크롤: {'frames': 91, 'distinct_positions': 1, 'settled_at_ms': 6, 'final': 1124}"],15.5),
 ('노트의 CSS 전체: 0.56초 동안 여러 위치를 거쳐 간다',[
  '[노트의 CSS 전체] 제목 위치 80px, 헤더 아래 끝 64px -> 보임',
  "!ok     스크롤: {'frames': 91, 'distinct_positions': 34, 'settled_at_ms': 564, 'final': 1124}",
  '!ok     0.1초 간격 위치: [0, 160, 785, 998, 1086, 1120, 1124, 1124, 1124, 1124, 1124, 1124]'],15.5),
 ('같은 CSS에서 "모션 줄이기"를 켠 것으로 흉내 내면: 다시 한 번에 간다',[
  '모션 줄이기 켬 -> no-preference 일치: False',
  '[노트의 CSS 전체 + 모션 줄이기] 제목 위치 80px, 헤더 아래 끝 64px -> 보임',
  "!    스크롤: {'frames': 91, 'distinct_positions': 1, 'settled_at_ms': 9, 'final': 1124}"],15.5)],fs=15.5)
term('i_11',O+'목_11_터미널_rem과_where의_효과.png',[
 ('5rem은 몇 px인가 · 제목의 scroll-margin-top 계산 값',[
  '[계산된 값] 80px',
  '![html 글자 크기 20px일 때] 100px'],18),
 ('뒤에 .chapter { scroll-margin-top: 2rem; } 을 한 줄 더 썼을 때',[
  '!ok [:where 사용 + 뒤에 .chapter 2rem] 계산된 값: 32px',
  '!bad [:where 없이 + 뒤에 .chapter 2rem] 계산된 값: 80px',
  '# :where 사용 = .prose :where(h2, h3, h4) · :where 없이 = .prose h2'],18)],fs=18)
