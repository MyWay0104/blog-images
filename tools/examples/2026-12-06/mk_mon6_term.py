# 월요일(12/7) 글의 터미널 화면 3장: run6/mon/run_all.out 에 남긴 실제 출력을 옮긴다
from term6 import term
O='/home/claude/out/mon/'
term('a_03',O+'월_03_터미널_서버_켜기.png',[
 ('터미널 1 · 서버를 켠 창',[
  '$ cd /work/reading-notes',
  '$ python3 -m http.server 8000 --bind 127.0.0.1',
  '!Serving HTTP on 127.0.0.1 port 8000 (http://127.0.0.1:8000/) ...']),
 ('터미널 2 · 8000번 포트에서 누가 기다리고 있나',[
  '$ lsof -iTCP:8000 -sTCP:LISTEN -n -P',
  'COMMAND PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME',
  '!python3 574 root    3u  IPv4    928      0t0  TCP 127.0.0.1:8000 (LISTEN)'])],fs=20)
term('a_04',O+'월_04_터미널_HTTP_요청과_응답.png',[
 ('터미널 2 · 요청을 보내는 쪽',[
  '$ curl -i http://localhost:8000/notes.json',
  '!HTTP/1.0 200 OK',
  '!Server: SimpleHTTP/0.6 Python/3.13.18',
  'Date: Sun, 06 Dec 2026 11:33:39 GMT',
  'Content-type: application/json',
  'Content-Length: 85',
  'Last-Modified: Sun, 06 Dec 2026 11:33:38 GMT',
  '',
  '[',
  '  {"title": "달리기를 다룬 에세이"},',
  '  {"title": "파이썬 입문서"}',
  ']']),
 ('터미널 1 · 서버 쪽에 찍힌 기록',[
  '!127.0.0.1 - - [06/Dec/2026 20:33:39] "GET /notes.json HTTP/1.1" 200 -']),
 ('서버를 끈 뒤 · 같은 요청을 다시 보내면',[
  '$ curl -i http://localhost:8000/notes.json',
  '!bad curl: (7) Failed to connect to localhost port 8000 after 0 ms: Couldn\'t connect to server'])],fs=19)
term('a_08',O+'월_08_터미널_듣는_주소_비교.png',[
 ('서버를 --bind 127.0.0.1 로 켰을 때',[
  '$ lsof -iTCP:8000 -sTCP:LISTEN -n -P',
  'COMMAND PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME',
  '!python3 574 root    3u  IPv4    928      0t0  TCP 127.0.0.1:8000 (LISTEN)',
  '$ curl -i http://192.0.2.2:8000/notes.json',
  '!bad curl: (7) Failed to connect to 192.0.2.2 port 8000 after 0 ms: Couldn\'t connect to server']),
 ('서버를 --bind 0.0.0.0 으로 켰을 때',[
  '$ lsof -iTCP:8000 -sTCP:LISTEN -n -P',
  'COMMAND PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME',
  '!python3 678 root    3u  IPv4   3239      0t0  TCP *:8000 (LISTEN)',
  '$ curl -i http://192.0.2.2:8000/notes.json',
  '!ok HTTP/1.0 200 OK',
  'Server: SimpleHTTP/0.6 Python/3.13.18',
  '# (이하 응답 헤더와 본문은 앞의 화면과 같음)']),
 ('0.0.0.0 으로 켠 서버 쪽에 찍힌 기록',[
  '!192.0.2.2 - - [06/Dec/2026 20:33:43] "GET /notes.json HTTP/1.1" 200 -'])],fs=19)
