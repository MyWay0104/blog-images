# 화요일(12/22) 글의 터미널 화면: /work/reading-notes-auto 에서 실제로 실행한 weekly_digest.py 의 출력을 옮긴다 (Python 3.13.18, pydantic 2.13.5, 리눅스). 명령은 실행한 그대로 python3
from term6 import term
O='/home/claude/out/tue/'
term('l_11',O+'화_11_터미널_같은_입력이면_같은_결과.png',[
 ('같은 노트로 두 번 실행한다 · weekly_digest.py',[
  '$ python3 weekly_digest.py notes.csv 2026-12-14 2026-12-20 digest.md',
  'digest.md 저장 (기록 6건)',
  '!ok sha256 7d8ade1159632eab',
  '$ python3 weekly_digest.py notes.csv 2026-12-14 2026-12-20 digest.md',
  'digest.md 저장 (기록 6건)',
  '!ok sha256 7d8ade1159632eab'],18),
 ('만들어진 요약 · digest.md',[
  '$ cat digest.md',
  '\u200b# 독서 노트 요약 2026-12-14 ~ 2026-12-20',
  '',
  '- 기록 6건, 읽은 쪽수 175쪽',
  '- 한 번에 평균 29.2쪽, 중앙값 29.5쪽',
  '',
  '## 달리기 입문서 (95쪽)',
  '- 2026-12-14 아침에 읽음. 꾸준함에 대한 부분에 밑줄',
  '- 2026-12-15 지하철에서 조금',
  '- 2026-12-19 마지막 장까지',
  '# (아래 "통계 입문서" 부분은 생략)'],18),
 ('노트를 한 줄 더하면 결과도 달라진다',[
  '$ python3 weekly_digest.py notes_plus.csv 2026-12-14 2026-12-20 digest_plus.md',
  'digest_plus.md 저장 (기록 7건)',
  '!sha256 47f7dce0e278246e'],18),
 ('노트가 없는 기간이면 빈 요약을 만들지 않고 오류로 끝난다 (종료 코드 1)',[
  '$ python3 weekly_digest.py notes.csv 2026-12-21 2026-12-27 digest_next.md',
  '# (오류 메시지 앞의 7줄은 생략)',
  '!bad ValueError: 2026-12-21 ~ 2026-12-27 사이의 노트가 없습니다'],18)],fs=18)
