# 금요일(12/25) 글의 터미널 화면: /work/reading-notes-web 에서 실제로 실행한 build.jsx, esbuild, check_page.py 의 출력을 옮긴다 (Node 22.23.5, React 19.2.8, Tailwind CSS 4.3.3, Chromium 158, 2026-12-20 실행). 324자짜리 HTML 한 줄은 화면 폭에 맞춰 다섯 줄로 나눠 적었다
from term6 import term
O='/home/claude/out/fri/'
term('o_10',O+'금_10_터미널_React로_HTML_Tailwind로_CSS.png',[
 ('카드 한 장을 만든다 · build.jsx',[
  '$ node_modules/.bin/tsx build.jsx',
  '![1] React가 만든 HTML: 324 자',
  '<article class="mx-auto max-w-sm rounded-2xl bg-white p-6 shadow-lg">',
  '<h2 class="text-xl font-bold text-slate-900">달리기 입문서</h2>',
  '<p class="mt-1 text-slate-500">오늘은 <!-- -->32<!-- -->쪽까지</p>',
  '<button class="rounded-lg bg-sky-600 px-4 py-2 font-semibold text-white',
  ' hover:bg-sky-700 mt-4">다시 읽기 <!-- -->0<!-- -->번</button></article>',
  '[2] 소스에서 찾은 클래스 이름: 19 개',
  '![3] Tailwind가 만든 CSS: 8631 자 (클래스가 없을 때의 기본 CSS 4614 자)',
  '!ok     .rounded-2xl 규칙이 있는가: 있다',
  '!ok     .bg-sky-600 규칙이 있는가: 있다',
  '!bad     .bg-red-500 규칙이 있는가: 없다',
  '[4] dist 폴더에 HTML 3개와 style.css를 썼다'],16)],fs=16)
term('o_12',O+'금_12_터미널_버튼을_누르기_전과_뒤.png',[
 ('브라우저용 JavaScript를 파일 하나로 묶는다 · esbuild',[
  '$ node_modules/.bin/esbuild client.jsx --bundle --jsx=automatic --minify --outfile=dist/client.js',
  '  dist/client.js  190.2kb'],14.5),
 ('네 페이지를 열어 버튼을 한 번 누른다 · check_page.py',[
  '$ python3 check_page.py',
  'Chromium 158.0.8127.36',
  "React가 만든 HTML만: 카드 모서리 0px, 누르기 전 '다시 읽기 0번' -> 누른 뒤 '다시 읽기 0번', 콘솔 오류 0건",
  "Tailwind CSS를 더한 것: 카드 모서리 16px, 누르기 전 '다시 읽기 0번' -> 누른 뒤 '다시 읽기 0번', 콘솔 오류 0건",
  "!ok hydrateRoot로 동작을 연결한 것: 카드 모서리 16px, 누르기 전 '다시 읽기 0번' -> 누른 뒤 '다시 읽기 1번', 콘솔 오류 0건",
  "!ok React 없이 JavaScript로 만든 것: 카드 모서리 16px, 누르기 전 '다시 읽기 0번' -> 누른 뒤 '다시 읽기 1번', 콘솔 오류 0건"],14.5)],fs=14.5)
