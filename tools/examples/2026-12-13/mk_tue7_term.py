# 화요일(12/15) 글의 터미널 화면: /work/reading-notes-wait 에서 실제로 실행한 출력을 옮긴다 (Python 3.13.18, requests 2.34.2, urllib3 2.8.0)
# Ctrl+C 대신 같은 신호(SIGINT)를 kill -INT 로 보냈다. 전체 출력은 ask_int.out, ask_except.out, ask_stop.out, ask_timeout.out, ask_timeout_time.out, ask_off.out, ask_wait.out, ask_drip.out 에 보관
from term6 import term
O='/home/claude/out/tue/'
term('g_05',O+'화_05_터미널_기다리다_멈췄을_때.png',[
 ('30초 뒤에 답하는 연습용 서버에 요청을 보내고, 3초 뒤에 멈췄다 · ask.py',[
  '$ python3 ask.py',
  '# 노랑: 내 코드 · 초록: requests · 파랑: urllib3 · 빨강: 먼저 읽을 마지막 두 줄',
  'Traceback (most recent call last):',
  '!  File "/work/reading-notes-wait/ask.py", line 3, in <module>',
  '    response = requests.post(',
  '!ok   File "…/requests/api.py", line 134, in post',
  '!ok   File "…/requests/sessions.py", line 784, in send',
  '!ok   File "…/requests/adapters.py", line 696, in send',
  '!blue   File "…/urllib3/connectionpool.py", line 540, in _make_request',
  '    response = conn.getresponse()',
  '  File "/usr/local/lib/python3.13/http/client.py", line 1478, in getresponse',
  '  File "/usr/local/lib/python3.13/http/client.py", line 304, in _read_status',
  '  File "/usr/local/lib/python3.13/socket.py", line 723, in readinto',
  '!bad     return self._sock.recv_into(b)',
  '!bad KeyboardInterrupt',
  '# (…는 /root/.local/lib/python3.13/site-packages. File 줄 13개 가운데 5개와 코드 줄 대부분은 생략)'],16.5)],fs=16.5)
term('g_07',O+'화_07_터미널_끝까지_기다리면.png',[
 ('멈추지 않고 끝까지 기다리면 · ask.py',[
  '$ time python3 ask.py',
  "!ok {'summary': '30초 만에 만든 요약'}",
  '',
  '!real    0m30.144s',
  '# (user, sys 줄은 생략)'],19)],fs=19)
term('g_09',O+'화_09_터미널_except로_잡을_수_있나.png',[
 ('except Exception으로 감싸도 잡히지 않는다 · ask_except.py',[
  '$ python3 ask_except.py',
  'Traceback (most recent call last):',
  '# (가운데 줄 생략)',
  '  File "/usr/local/lib/python3.13/socket.py", line 723, in readinto',
  '    return self._sock.recv_into(b)',
  '!bad KeyboardInterrupt'],17.5),
 ('except KeyboardInterrupt로는 잡힌다 · ask_stop.py',[
  '$ python3 ask_stop.py',
  '!ok 기다리는 중에 멈췄습니다.'],17.5),
 ('KeyboardInterrupt는 Exception의 자식이 아니다',[
  '$ python3 -c "print(KeyboardInterrupt.__mro__)"',
  "(<class 'KeyboardInterrupt'>, <class 'BaseException'>, <class 'object'>)",
  '$ python3 -c "print(issubclass(KeyboardInterrupt, Exception))"',
  '!False'],17.5)],fs=17.5)
term('g_10',O+'화_10_터미널_세_가지_끝.png',[
 ('① 서버가 꺼져 있을 때: 기다려 보지도 못하고 끝난다 · ask.py',[
  '$ python3 ask.py',
  '# (위쪽 줄 생략)',
  "!bad requests.exceptions.ConnectionError: HTTPConnectionPool(host='127.0.0.1', port=8000):",
  '!bad Max retries exceeded with url: /summarize (Caused by NewConnectionError("HTTPConnection(',
  "!bad host='127.0.0.1', port=8000): Failed to establish a new connection: [Errno 111]",
  '!bad Connection refused"))',
  '# (한 줄로 나온 오류를 네 줄로 나눠 옮김)'],16),
 ('② 서버는 느린데 timeout을 5로 줄였을 때: 5초 뒤 스스로 끝낸다 · ask_timeout.py',[
  '$ python3 ask_timeout.py',
  '# (위쪽 줄 생략)',
  "!bad requests.exceptions.ReadTimeout: HTTPConnectionPool(host='127.0.0.1', port=8000):",
  '!bad Read timed out. (read timeout=5)',
  '# (한 줄로 나온 오류를 두 줄로 나눠 옮김)'],16),
 ('③ 기다리는 중에 사람이 멈췄을 때 · ask.py',[
  '$ python3 ask.py',
  '# (위쪽 줄 생략)',
  '!bad KeyboardInterrupt'],16)],fs=16)
term('g_13',O+'화_13_터미널_timeout은_전체_시간이_아니다.png',[
 ('30초 동안 아무것도 보내지 않는 서버 + timeout=5 · ask_timeout.py',[
  '$ time python3 ask_timeout.py',
  '# (위쪽 줄 생략)',
  "!bad requests.exceptions.ReadTimeout: HTTPConnectionPool(host='127.0.0.1', port=8000):",
  '!bad Read timed out. (read timeout=5)',
  '',
  '!real    0m5.153s'],17),
 ('3초마다 한 줄씩 보내는 서버 + timeout=5 · ask_drip.py',[
  '$ time python3 ask_drip.py',
  '달리기를',
  '다룬',
  '에세이의',
  '요약',
  '끝',
  '',
  '!ok real    0m15.162s',
  '# 15초가 걸렸지만 ReadTimeout은 나지 않았다 (두 화면 모두 user, sys 줄은 생략)'],17)],fs=17)
