# 수요일(12/16) 글의 터미널 화면: /work/reading-notes-md 에서 실제로 실행한 출력을 옮긴다
# (markdown-it-py 4.2.0, marko 2.1.2, mistune 3.4.0, Markdown 3.11, marked 18.0.10, pandoc 3.1.3, markdownlint-cli 0.49.0). 전체 출력은 render_all.out, render_single.out, summary.out, lint_default.out, lint_atx.out 에 보관
from term6 import term
O='/home/claude/out/wed/'
term('h_06',O+'수_06_터미널_변환기_여섯_개의_결과.png',[
 ('구분선을 문단 바로 아래에 붙여 쓴 파일 · note_stuck.md',[
  '$ cat note_stuck.md',
  '달리기를 다룬 에세이를 읽었다.',
  '매일 조금씩 달리는 이야기가 좋았다.',
  '!---',
  '다음에는 소설을 읽을 예정이다.'],17.5),
 ('변환기 여섯 개로 HTML을 만들었다 · render_all.py 출력 가운데 이 파일 부분',[
  '$ python3 render_all.py',
  '[markdown-it-py]',
  '!bad <h2>달리기를 다룬 에세이를 읽었다.',
  '!bad 매일 조금씩 달리는 이야기가 좋았다.</h2>',
  '<p>다음에는 소설을 읽을 예정이다.</p>',
  '[marko]',
  '# (위와 같은 세 줄)',
  '[mistune]',
  '# (위와 같은 세 줄)',
  '[marked]',
  '# (위와 같은 세 줄)',
  '[pandoc commonmark]',
  '# (줄바꿈 위치만 다른 <h2>와 <p>)',
  '[pandoc gfm]',
  '# (id 속성이 붙은 <h2>와 <p>)'],17.5)],fs=17.5)
term('h_08',O+'수_08_터미널_다르게_읽는_변환기_둘.png',[
 ('같은 파일을 다르게 읽는 변환기 둘 · note_stuck.md',[
  '[Python-Markdown]',
  '!ok <p>달리기를 다룬 에세이를 읽었다.',
  '!ok 매일 조금씩 달리는 이야기가 좋았다.</p>',
  '!ok <hr />',
  '<p>다음에는 소설을 읽을 예정이다.</p>',
  '[pandoc markdown]',
  '!<p>달리기를 다룬 에세이를 읽었다. 매일 조금씩 달리는 이야기가 좋았다. —',
  '!다음에는 소설을 읽을 예정이다.</p>'],16.5),
 ('문단이 한 줄일 때는 둘 다 제목으로 읽는다 · note_single.md',[
  '$ cat note_single.md',
  '달리기를 다룬 에세이를 읽었다.',
  '---',
  '다음에는 소설을 읽을 예정이다.',
  '[Python-Markdown]',
  '!bad <h2>달리기를 다룬 에세이를 읽었다.</h2>',
  '<p>다음에는 소설을 읽을 예정이다.</p>',
  '[pandoc markdown]',
  '!bad <h2 id="달리기를-다룬-에세이를-읽었다.">달리기를 다룬 에세이를',
  '!bad 읽었다.</h2>',
  '<p>다음에는 소설을 읽을 예정이다.</p>'],16.5)],fs=16.5)
term('h_12',O+'수_12_터미널_구분선_표기별_결과.png',[
 ('구분선 줄만 바꾼 파일 여덟 개의 결과 태그 · summary.py',[
  '$ python3 summary.py',
  '# 왼쪽: 문단 바로 아래에 쓴 줄 · 오른쪽: 결과 HTML에 나온 태그 순서',
  '[markdown-it-py]',
  '!bad   ---          h2 p',
  '!ok   빈 줄 + ---    p hr p',
  '!ok   ***          p hr p',
  '!ok   ___          p hr p',
  '!ok   - - -        p hr p',
  '!bad   ----------   h2 p',
  '!bad   -            h2 p',
  '!bad   ===          h1 p',
  '# (marko, mistune, marked, pandoc commonmark, pandoc gfm도 위와 같은 여덟 줄)',
  '[Python-Markdown]',
  '!ok   ---          p hr p',
  '!ok   빈 줄 + ---    p hr p',
  '!ok   ***          p hr p',
  '!ok   ___          p hr p',
  '!ok   - - -        p hr p',
  '!ok   ----------   p hr p',
  '  -            p',
  '  ===          p',
  '[pandoc markdown]',
  '  ---          p',
  '!ok   빈 줄 + ---    p hr p',
  '  ***          p',
  '  ___          p',
  '  - - -        p',
  '  ----------   p',
  '  -            p',
  '  ===          p'],16)],fs=16)
term('h_14',O+'수_14_터미널_빈_줄을_넣는_전처리.png',[
 ('받아 온 Markdown과 닮은 파일 · note_notion_like.md',[
  '$ cat note_notion_like.md',
  '# 3월의 독서 노트',
  '달리기를 다룬 에세이를 읽었다.',
  '매일 조금씩 달리는 이야기가 좋았다.',
  '!---',
  '다음에는 소설을 읽을 예정이다.',
  '```text',
  '코드 블록 안의 줄',
  '---',
  '```'],17.5),
 ('구분선 앞에 빈 줄을 넣은 뒤 다시 변환 · fix_rules.py',[
  '$ python3 fix_rules.py note_notion_like.md',
  '!bad 고치기 전 -> h1 h2 p pre',
  '!ok 고친 뒤 -> h1 p hr p pre',
  '$ python3 fix_rules.py note_stuck.md',
  '!bad 고치기 전 -> h2 p',
  '!ok 고친 뒤 -> p hr p'],17.5)],fs=17.5)
term('h_15',O+'수_15_터미널_markdownlint로_미리_잡기.png',[
 ('기본 설정으로 검사 · markdownlint-cli 0.49.0',[
  '$ markdownlint note_stuck.md',
  '!note_stuck.md:1 error MD022/blanks-around-headings Headings should be surrounded by',
  '!blank lines [Expected: 1; Actual: 0; Below] [Context: "달리기를 다룬 에세이를 읽었다."]',
  'note_stuck.md:1 error MD041/first-line-heading/first-line-h1 First line in a file should',
  'be a top-level heading [Context: "달리기를 다룬 에세이를 읽었다."]',
  "!note_stuck.md:2:20 error MD026/no-trailing-punctuation Trailing punctuation in heading",
  "![Punctuation: '.']",
  '# (세 줄로 나온 출력을 화면 폭에 맞춰 나눠 옮김)'],15),
 ('제목은 # 방식만 쓰도록 정해 두고 검사 · lint_atx.json',[
  '$ cat lint_atx.json',
  '{',
  '  "default": false,',
  '  "MD003": { "style": "atx" }',
  '}',
  '$ markdownlint -c lint_atx.json note_stuck.md note_blank.md',
  '!bad note_stuck.md:1 error MD003/heading-style Heading style [Expected: atx; Actual: setext]',
  '# (빈 줄을 넣은 note_blank.md에는 아무것도 나오지 않았다)'],15)],fs=15)
