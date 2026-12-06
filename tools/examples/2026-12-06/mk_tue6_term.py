# 화요일(12/8) 글의 터미널 화면: /work/reading-notes-api 에서 실제로 실행한 출력을 옮긴다 (uvicorn 0.54.0, starlette 1.7.0, Python 3.13.18)
from term6 import term
O='/home/claude/out/tue/'
term('b_06',O+'화_06_터미널_python과_uvicorn_비교.png',[
 ('python으로 main.py만 실행했을 때',[
  '$ python3 main.py',
  '# (아무것도 출력되지 않고 바로 끝난다)']),
 ('uvicorn으로 실행했을 때 · 터미널 1',[
  '$ uvicorn main:app --port 8000',
  'INFO:     Started server process [2152]',
  'INFO:     Waiting for application startup.',
  "INFO:     ASGI 'lifespan' protocol appears unsupported.",
  'INFO:     Application startup complete.',
  '!INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)',
  '!ok INFO:     127.0.0.1:39242 - "GET / HTTP/1.1" 200 OK']),
 ('요청을 보내는 쪽 · 터미널 2',[
  '$ curl -i http://localhost:8000/',
  'HTTP/1.1 200 OK',
  'date: Sun, 06 Dec 2026 11:48:00 GMT',
  '!server: uvicorn',
  'content-type: text/plain',
  'content-length: 13',
  '',
  'Hello, world!',
  '$ lsof -iTCP:8000 -sTCP:LISTEN -n -P',
  'COMMAND  PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME',
  '!uvicorn 2152 root    6u  IPv4   7818      0t0  TCP 127.0.0.1:8000 (LISTEN)'])],fs=19)
term('b_10',O+'화_10_터미널_프레임워크_앱_응답.png',[
 ('터미널 1 · 같은 uvicorn으로 프레임워크 앱을 실행',[
  '$ uvicorn notes_app:app --port 8000',
  'INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)',
  'INFO:     127.0.0.1:33388 - "GET /notes HTTP/1.1" 200 OK',
  'INFO:     127.0.0.1:33404 - "GET /nope HTTP/1.1" 404 Not Found',
  'INFO:     127.0.0.1:33420 - "POST /notes HTTP/1.1" 405 Method Not Allowed']),
 ('터미널 2 · 등록한 주소로 GET',[
  '$ curl -i http://localhost:8000/notes',
  '!ok HTTP/1.1 200 OK',
  'date: Sun, 06 Dec 2026 11:48:22 GMT',
  'server: uvicorn',
  'content-length: 75',
  'content-type: application/json',
  '',
  '[{"title":"달리기를 다룬 에세이"},{"title":"파이썬 입문서"}]']),
 ('터미널 2 · 등록하지 않은 주소, 등록하지 않은 메서드',[
  '$ curl -i http://localhost:8000/nope',
  '!bad HTTP/1.1 404 Not Found',
  '# (헤더 생략)',
  'Not Found',
  '$ curl -i -X POST http://localhost:8000/notes',
  '!bad HTTP/1.1 405 Method Not Allowed',
  'allow: HEAD, GET',
  '# (나머지 헤더 생략)',
  'Method Not Allowed'])],fs=19)
