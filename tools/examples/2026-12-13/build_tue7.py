from lib import *
# 대표 예시: 폴더 reading-notes-wait. 독서 노트 요약을 요청하는 ask.py와, 30초 뒤에 답하는 연습용 서버 slow_server.py. 실습 때의 파일 이름(01_api_direct.py)과 로컬 LLM은 도입부에서 한 번만 연결한다
T='[AI활용] Python KeyboardInterrupt 오류 해결: recv_into에서 멈춘 traceback 읽는 법'
S_PYX='출처: Python 공식 문서 "Built-in Exceptions"(docs.python.org/ko/3/builtins/exceptions.html), 2026-12-13 캡처'
S_SIG='출처: Python 공식 문서 "signal — 비동기 이벤트에 대한 처리기 설정"(docs.python.org/ko/3/library/signal.html), 2026-12-13 캡처'
S_REQ='출처: Requests 문서 "Quickstart"(requests.readthedocs.io/en/latest/user/quickstart/), 2026-12-13 캡처'
S_OLL='출처: Ollama 문서 "FAQ"(docs.ollama.com/faq), 2026-12-13 캡처'
S_RUN='리눅스 환경의 Python 3.13.18, requests 2.34.2에서 실제로 실행한 명령과 출력을 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
b=''
b+=IMG(1,'화_01_썸네일.png','대표 이미지(썸네일)')
b+=P('로컬 LLM에 요청을 보내는 파일을','실행하다가 traceback을 만났습니다.','노트에는 요약된 세 줄이 남아 있습니다.')
b+=CODE(r'''File "...\http\client.py", line 719, in readinto
    return self._sock.recv_into(b)
KeyboardInterrupt''',[('KeyboardInterrupt','#ff8787'),('recv_into','#ffd43b')])
b+=P('그때의 질문은','노트에 이렇게 적혀 있습니다.')
b+=Q('디버거(F5)로 `01_api_direct.py`를 실행했더니 오류가 난 이유는?')
b+=P('LLM에게 받은 설명을','노트에 적어 뒀는데,','"검토 필요" 표시가 붙어 있었습니다.')
b+=P('이번에 같은 상황을 다시 만들어','공식 문서와 함께 확인했습니다.','노트와 다른 곳도 있었습니다.')
b+=P('결론부터 적으면,','**==KeyboardInterrupt는 코드가 틀려서 나는 오류가 아닙니다. 프로그램이 서버의 응답을 기다리는 동안 Ctrl+C 같은 중단 키가 들어왔다는 기록입니다. traceback의 마지막 줄은 무슨 일이 일어났는지, 그 윗줄은 그때 어디에 있었는지를 말합니다. `recv_into`는 응답을 기다리던 자리입니다. 고칠 것은 코드가 아니라 기다리는 방법입니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-13','대상: Python 3.13.18, requests 2.34.2, urllib3 2.8.0(실행), Python 공식 문서 한국어판(캡처한 날 3.15.3 화면), Requests 문서(2.34.2), Ollama 문서','근거: Python 공식 문서의 "Built-in Exceptions", "signal", "socket", Requests 문서의 "Quickstart"와 "Advanced Usage", Ollama 문서의 "FAQ", CPython 저장소의 소스(v3.13.5, v3.11.9 태그)','제 기록: 2026-08 실습 노트에 남은 traceback 세 줄과 질문 하나, 그때 LLM에게 받아 적어 둔 설명입니다. 노트에는 "검토 필요" 표시가 붙어 있습니다','실행 화면: 리눅스 환경에서 실제로 실행한 명령과 출력을 옮겨 그린 것입니다. Ctrl+C를 누르는 대신 같은 신호(SIGINT)를 `kill -INT`로 보냈습니다','확인하지 않은 환경: Windows, VS Code 디버거, 실제 Ollama','예제 이름: 실습 때의 파일과 로컬 LLM 대신, 독서 노트 요약을 요청하는 `ask.py`와 30초 뒤에 답하는 연습용 서버로 바꿔 설명합니다')
b+=HR()
b+=H1('1. 아래에서부터, 두 줄만 먼저')
b+=IMG(2,'화_02_도식_아래에서부터_두_줄.png','traceback을 읽는 순서. 1번(맨 아랫줄) KeyboardInterrupt: 무슨 일이 일어났나. 예외의 이름이고, 멈추라는 신호가 들어왔다는 뜻이다. 2번(그 윗줄) return self._sock.recv_into(b): 그때 어디에 있었나. 소켓에서 바이트를 받으려고 기다리던 자리다. 3번 File 줄: 그 코드가 있는 파일 이름, 줄 번호, 함수 이름. 코드가 틀린 자리가 아니라 기다리던 자리에서, 밖에서 들어온 신호로 멈춘 기록이다')
b+=P('traceback은 길어 보여도','읽는 순서가 정해져 있습니다.','**맨 아래 두 줄부터 봅니다.**')
b+=TABLE(['줄','적힌 것','알려 주는 것'],[
['맨 아랫줄','`KeyboardInterrupt`','무슨 일이 일어났나 (예외 이름)'],
['그 윗줄','`return self._sock.recv_into(b)`','그때 실행 중이던 코드'],
['그 윗줄','`File "…", line 719, in readinto`','그 코드가 있는 파일, 줄, 함수']])
b+=P('`recv_into`는 소켓의 메서드입니다.','Python 문서는 소켓에서 바이트를 받아','버퍼에 담는 메서드라고 설명합니다.')
b+=P('받을 바이트가 아직 없으면','올 때까지, 또는 정해 둔 시간까지','그 줄에서 기다립니다.')
b+=P('**두 줄을 합치면 이렇게 읽힙니다.**','응답을 기다리던 중에,','멈추라는 신호가 들어왔다.')
b+=HR()
b+=H1('2. KeyboardInterrupt는 밖에서 들어온다')
b+=IMG(3,'화_03_Python문서_KeyboardInterrupt.png','Python 공식 문서 "Built-in Exceptions"의 KeyboardInterrupt 항목(영어). 사용자가 인터럽트 키(보통 Control-C 또는 Delete)를 누르면 발생한다. 실행 중에 인터럽트 확인이 주기적으로 이뤄진다. Exception을 잡는 코드에 실수로 잡혀서 인터프리터가 끝나지 못하는 일이 없도록 BaseException을 상속한다. 참고: 예측할 수 없는 시점에 발생할 수 있어 프로그램이 일관되지 않은 상태로 남을 수 있으므로, 보통은 프로그램이 최대한 빨리 끝나게 두는 편이 좋다',S_PYX)
b+=P('Python 문서의 설명입니다.','한국어판에도 영어로 실려 있어서','제가 옮겨 적습니다.')
b+=P('**사용자가 인터럽트 키를 누르면','일어나는 예외입니다.**','보통은 Control-C나 Delete라고 합니다.')
b+=P('코드 어딘가에서','`raise`로 일으킨 것이 아닙니다.','프로그램 밖에서 들어온 것입니다.')
b+=IMG(4,'화_04_Python문서_SIGINT와_KeyboardInterrupt.png','Python 공식 문서 "signal — 비동기 이벤트에 대한 처리기 설정"의 일반 규칙. 소수의 기본 처리기가 설치된다. SIGPIPE는 무시되고, SIGINT는 부모 프로세스가 변경하지 않았다면 KeyboardInterrupt 예외로 번역된다',S_SIG)
b+=P('들어오는 길은 signal 문서에 있습니다.','문서는 SIGINT라는 신호를','"키보드 인터럽트 (CTRL + C)"라고 적습니다.')
b+=P('그리고 SIGINT는','부모 프로세스가 바꾸지 않았다면','`KeyboardInterrupt` 예외로 번역됩니다.')
b+=P('**키보드에서 신호가 오고,','파이썬이 그 신호를 예외로 바꿉니다.**','그 순간 실행 중이던 줄에 찍힙니다.')
b+=P('노트에는 한 가지가 더 적혀 있습니다.','VS Code 디버거의 정지 버튼을 눌러도','이 예외가 난다는 설명입니다.')
b+=P('**이 부분은 확인하지 못했습니다.**','VS Code 문서의 Python 디버깅 페이지와','debugpy 위키의 설정 표를 읽었습니다.')
b+=P('정지 버튼이 프로그램에','무엇을 보내는지는','두 곳 모두 적혀 있지 않았습니다.')
b+=P('그때 무엇을 눌렀는지도','기록에 남아 있지 않습니다.','그래서 "확인 필요"로 둡니다.')
b+=HR()
b+=H1('3. 같은 상황을 다시 만들기')
b+=P('로컬 LLM 대신','30초 뒤에 답하는 연습용 서버를','표준 라이브러리로 만들었습니다.')
b+=CODE('''import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers["Content-Length"])
        self.rfile.read(length)
        time.sleep(30)
        body = json.dumps({"summary": "30초 만에 만든 요약"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()''',[('time.sleep(30)','#ffd43b')])
b+=BOX('**블록 단위로 보면** (파일 이름 `slow_server.py`)','1~3번째 줄 `import ...`: JSON 변환, 시간 지연, HTTP 서버에 쓰는 표준 라이브러리를 불러온다','6~7번째 줄 `class Handler`, `def do_POST`: POST 요청이 오면 할 일을 적는 자리다','8~9번째 줄: 요청 본문의 길이를 확인하고, 그만큼 본문을 읽는다','10번째 줄 `time.sleep(30)`: 30초 동안 아무것도 보내지 않는다. 답을 만드는 데 오래 걸리는 서버를 흉내 낸 줄이다','11~16번째 줄: 요약 한 줄을 JSON으로 만들어 응답으로 보낸다','19번째 줄: 내 컴퓨터(127.0.0.1)의 8000번 포트에서 요청을 계속 받는다')
b+=P('요청을 보내는 쪽은','`ask.py`입니다.')
b+=CODE('''import requests

response = requests.post(
    "http://127.0.0.1:8000/summarize",
    json={"note": "달리기를 다룬 에세이"},
    timeout=120,
)
print(response.json())''',[('requests.post(','#ffd43b'),('timeout=120','#8ce99a')])
b+=BOX('**줄 단위로 보면** (파일 이름 `ask.py`)','1번째 줄 `import requests`: HTTP 요청을 보내는 라이브러리를 불러온다','3번째 줄 `requests.post(`: POST 요청을 보내고, 응답이 올 때까지 이 줄에서 기다린다','4번째 줄: 요청을 받을 주소. 위에서 띄운 연습용 서버다','5번째 줄 `json={"note": ...}`: 요약해 달라고 보낼 내용','6번째 줄 `timeout=120`: 기다리는 시간의 제한. 정확한 뜻은 8번에서 다시 본다','8번째 줄 `print(response.json())`: 응답의 JSON을 꺼내 출력한다')
b+=P('서버를 띄워 두고 `ask.py`를 실행한 뒤,','3초 뒤에 멈추는 신호를 보냈습니다.','Ctrl+C가 보내는 것과 같은 SIGINT입니다.')
b+=IMG(5,'화_05_터미널_기다리다_멈췄을_때.png','python3 ask.py를 실행하고 3초 뒤에 멈췄을 때의 traceback. 맨 위는 ask.py 3번째 줄의 requests.post, 그 아래로 requests의 api.py, sessions.py, adapters.py, urllib3의 connectionpool.py, 표준 라이브러리 http/client.py의 getresponse와 _read_status, socket.py 723번째 줄 readinto가 이어진다. 마지막 두 줄은 return self._sock.recv_into(b) 와 KeyboardInterrupt',S_RUN)
b+=P('**마지막 두 줄이','노트에 남은 것과 같습니다.**')
b+=P('전체 출력은 46줄이었고,','그 가운데 `File`로 시작하는 줄이','13개였습니다.')
b+=HR()
b+=H1('4. File 줄은 호출이 내려간 길')
b+=IMG(6,'화_06_도식_호출이_내려간_길.png','호출이 내려간 길. 내 코드 ask.py의 requests.post, requests의 post·request·send, urllib3의 conn.getresponse(), 표준 라이브러리 http/client.py의 getresponse·begin·_read_status, 표준 라이브러리 socket.py의 readinto와 self._sock.recv_into(b) 순서로 내려간다. 맨 아래 socket.py 층에서 바이트가 올 때까지 기다리다가 Ctrl+C로 KeyboardInterrupt가 났다. 그 아래 연습용 서버는 요청을 이미 받았고 30초 동안 답을 만드는 중이다')
b+=P('`File` 줄을 위에서부터 읽으면','누가 누구를 불렀는지가','순서대로 나옵니다.')
b+=TABLE(['층','traceback에 찍힌 곳','한 일'],[
['내 코드','`ask.py` 3번째 줄','`requests.post`를 불렀다'],
['requests','`api.py`, `sessions.py`, `adapters.py`','요청을 준비해 아래층에 넘겼다'],
['urllib3','`connectionpool.py`, `connection.py`','요청을 보낸 뒤 `conn.getresponse()`로 응답을 달라고 했다'],
['표준 라이브러리','`http/client.py`의 `getresponse`, `begin`, `_read_status`','응답의 첫 줄을 읽으려 했다'],
['표준 라이브러리','`socket.py`의 `readinto`','`recv_into`로 바이트를 기다렸다']])
b+=P('내가 쓴 줄은 맨 위 하나뿐입니다.','나머지는 라이브러리가','대신 내려간 길입니다.')
b+=P('요청은 이미 서버에 가 있었습니다.','서버 쪽 기록에는 30초 뒤에','답을 보내려다 실패한 흔적이 남았습니다.')
b+=P('보낸 쪽이 먼저 떠났기 때문입니다.','서버는 30초를 다 채운 뒤에야','보낼 곳이 없다는 것을 알았습니다.')
b+=P('**노트의 설명 가운데','"요청은 보냈고, 응답을 기다리던 중"이라는','부분은 맞았습니다.**')
b+=H2('노트의 요약과 다른 점: 파일 이름')
b+=P('노트의 요약에는 파일 이름이','`http\\client.py`로 적혀 있습니다.','제 실행에서 그 줄은 `socket.py`에 있었습니다.')
b+=TABLE(['확인한 곳','`return self._sock.recv_into(b)`가 있는 곳'],[
['제 실행 (Python 3.13.18)','`socket.py` 723번째 줄'],
['CPython 저장소 v3.13.5 태그','`socket.py` 719번째 줄'],
['CPython 저장소 v3.11.9 태그','`socket.py` 706번째 줄'],
['`http/client.py` (v3.11.9 태그, 3.13.18)','이 코드가 없다']])
b+=P('노트의 "719번째 줄"은','v3.13.5 태그의 `socket.py`와 맞습니다.','`http/client.py`에는 그 코드가 없었습니다.')
b+=P('요약하는 과정에서','파일 이름 줄이 하나 빠진 것으로 보입니다.','이 부분은 제 추론입니다.')
b+=P('그때 쓴 Python 버전은','기록에 남아 있지 않아서','확인하지 못했습니다.')
b+=P('**`File` 줄과 그 아래 코드 줄은','한 쌍입니다.**','옮겨 적을 때는 두 줄을 같이 옮깁니다.')
b+=HR()
b+=H1('5. 끝까지 기다리면 답이 온다')
b+=IMG(7,'화_07_터미널_끝까지_기다리면.png',"time python3 ask.py를 멈추지 않고 끝까지 기다린 결과. {'summary': '30초 만에 만든 요약'}이 출력되고 real 0m30.144s가 찍혔다",S_RUN)
b+=P('같은 파일을 다시 실행하고','이번에는 멈추지 않았습니다.')
b+=P('30.144초 뒤에 요약이 출력됐습니다.','코드는 한 글자도 바꾸지 않았습니다.')
b+=P('**처음부터 고장 난 코드가 아니었습니다.**','달라진 것은','끝까지 기다렸다는 점 하나입니다.')
b+=HR()
b+=H1('6. `except Exception`으로는 잡히지 않는다')
b+=P('오류라면 `try`와 `except`로','감싸면 되지 않을까 싶어서','그렇게 해 봤습니다.')
b+=CODE('''import requests

try:
    response = requests.post(
        "http://127.0.0.1:8000/summarize",
        json={"note": "달리기를 다룬 에세이"},
        timeout=120,
    )
    print(response.json())
except Exception as error:
    print("오류를 잡았습니다:", type(error).__name__)''',[('except Exception as error:','#ffd43b'),('try:','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 이름 `ask_except.py`)','3번째 줄 `try:`: 아래 블록에서 예외가 나는지 지켜본다','4~9번째 줄: 앞의 `ask.py`와 같은 요청과 출력','10번째 줄 `except Exception as error:`: `Exception`이나 그 자손인 예외가 나면 이 블록으로 온다. 예외는 `error`라는 이름에 담긴다','11번째 줄: 잡은 예외의 클래스 이름을 출력한다')
b+=IMG(8,'화_08_Python문서_예외_계층.png','Python 공식 문서 "Built-in Exceptions"의 Exception hierarchy 앞부분. BaseException 아래에 BaseExceptionGroup, GeneratorExit, KeyboardInterrupt, SystemExit, Exception이 나란히 있고, Exception 아래에 ArithmeticError 등이 이어진다',S_PYX)
b+=P('Python 문서의 예외 계층입니다.','맨 위에 `BaseException`이 있고,','그 바로 아래에 다섯 개가 나란히 있습니다.')
b+=P('**`KeyboardInterrupt`와 `Exception`은','형제입니다.**','부모와 자식 사이가 아닙니다.')
b+=P('문서에는 이유도 적혀 있습니다.','`Exception`을 잡는 코드에','실수로 걸리지 않게 하려는 것입니다.')
b+=P('걸려 버리면 Ctrl+C를 눌러도','프로그램이 끝나지 않게 됩니다.')
b+=IMG(9,'화_09_터미널_except로_잡을_수_있나.png','세 가지 실행 결과. except Exception으로 감싼 ask_except.py는 멈췄을 때 traceback이 그대로 나오고 KeyboardInterrupt로 끝난다. except KeyboardInterrupt로 감싼 ask_stop.py는 "기다리는 중에 멈췄습니다."를 출력한다. KeyboardInterrupt.__mro__ 는 KeyboardInterrupt, BaseException, object이고 issubclass(KeyboardInterrupt, Exception)은 False다',S_RUN)
b+=TABLE(['감싼 방법','멈췄을 때의 결과'],[
['`except Exception`','잡히지 않는다. traceback이 그대로 나온다'],
['`except KeyboardInterrupt`','잡힌다. "기다리는 중에 멈췄습니다."가 출력된다']])
b+=P('`ask_stop.py`는 `except` 줄을','`except KeyboardInterrupt:`로 바꾸고','안내 문장을 출력하게 한 파일입니다.')
b+=P('잡을 수는 있지만','문서는 조심하라고 덧붙입니다.')
b+=P('이 예외는 언제 일어날지 알 수 없어서','프로그램이 어중간한 상태로','남을 수 있다는 것입니다.')
b+=P('**보통은 프로그램이 최대한 빨리','끝나게 두는 편이 좋다고 합니다.**')
b+=HR()
b+=H1('7. 같은 요청이 끝나는 네 가지 방식')
b+=P('같은 요청이 다르게 끝나는 경우를','두 가지 더 만들었습니다.','서버를 끈 경우와 timeout을 줄인 경우입니다.')
b+=IMG(10,'화_10_터미널_세_가지_끝.png','세 가지 실행 결과의 마지막 줄. 서버가 꺼져 있을 때는 requests.exceptions.ConnectionError(Connection refused), timeout을 5로 줄였을 때는 requests.exceptions.ReadTimeout(Read timed out. read timeout=5), 기다리는 중에 사람이 멈췄을 때는 KeyboardInterrupt',S_RUN)
b+=TABLE(['상황','마지막 줄','`except Exception`'],[
['서버가 꺼져 있다','`requests.exceptions.ConnectionError`','잡힌다'],
['서버가 timeout보다 느리다','`requests.exceptions.ReadTimeout`','잡힌다'],
['기다리는 중에 사람이 멈췄다','`KeyboardInterrupt`','잡히지 않는다'],
['끝까지 기다렸다','오류 없이 응답이 출력된다','해당 없음']])
b+=P('위의 두 예외는 requests가 만든 것이고,','둘 다 `Exception`의 자손입니다.','실행해서 잡히는 것까지 확인했습니다.')
b+=IMG(11,'화_11_도식_누가_먼저_끝냈는가.png','같은 요청, 네 가지 끝을 시간 축에 놓은 그림. 서버가 꺼져 있으면 기다려 보지도 못하고 ConnectionError로 끝난다. 사람이 3초에 멈추면 KeyboardInterrupt, timeout=5를 넘기면 5.153초에 ReadTimeout, 끝까지 기다리면 30.144초에 응답이 도착한다. 가운데 두 경우의 traceback은 같은 줄(recv_into)에서 끝났다')
b+=P('`ReadTimeout`의 traceback도','첫 덩어리는 같은 `recv_into` 줄에서','끝나 있었습니다.')
b+=P('같은 자리에서 기다리다가','누가 먼저 끝냈는지만 달랐습니다.')
b+=P('**마지막 줄의 예외 이름이','"누가 끝냈는가"를 말해 줍니다.**')
b+=HR()
b+=H1('8. timeout은 전체 시간의 제한이 아니다')
b+=IMG(12,'화_12_Requests문서_Timeouts.png','Requests 문서 Quickstart의 Timeouts와 Errors and Exceptions 항목(영어). timeout 매개변수로 정해 둔 초가 지나면 응답 기다리기를 멈추게 할 수 있고, 넣지 않으면 프로그램이 무기한 멈춰 있을 수 있다. Note: timeout은 응답 전체를 내려받는 시간의 제한이 아니라, 소켓에 바이트가 오지 않은 채 그 시간이 지나면 예외가 나는 것이다. 명시하지 않으면 시간 제한이 없다. 네트워크 문제에는 ConnectionError, 시간 초과에는 Timeout 예외가 난다',S_REQ)
b+=P('Requests 문서의 Timeouts 항목입니다.','`timeout`을 넣으면 정해 둔 초가 지났을 때','기다리기를 그만둡니다.')
b+=P('넣지 않으면','프로그램이 끝없이 멈춰 있을 수 있다고','문서는 경고합니다.')
b+=P('바로 아래의 Note가 중요합니다.','**`timeout`은 응답 전체를 받는 시간의','제한이 아닙니다.**')
b+=P('소켓에 바이트가 하나도 오지 않은 채로','그 시간이 지났을 때','예외가 난다는 설명입니다.')
b+=P('실행으로 확인했습니다.','3초마다 한 줄씩 보내는 서버를 만들고','`timeout=5`로 요청했습니다.')
b+=CODE('''for word in ["달리기를", "다룬", "에세이의", "요약", "끝"]:
    time.sleep(3)
    self.wfile.write((word + "\\n").encode())
    self.wfile.flush()''',[('time.sleep(3)','#ffd43b')])
b+=BOX('**줄 단위로 보면** (연습용 서버 `drip_server.py`의 응답 부분)','1번째 줄 `for word in [...]`: 낱말 다섯 개를 하나씩 꺼낸다','2번째 줄 `time.sleep(3)`: 3초를 쉰다','3번째 줄 `self.wfile.write(...)`: 낱말 하나를 응답으로 보낸다','4번째 줄 `self.wfile.flush()`: 모아 두지 않고 바로 내보낸다','다섯 번 되풀이하니 모두 15초가 걸린다. 나머지 줄은 `slow_server.py`와 같은 틀이고, 포트만 8001번이다')
b+=IMG(13,'화_13_터미널_timeout은_전체_시간이_아니다.png','timeout=5로 보낸 두 요청. 30초 동안 아무것도 보내지 않는 서버에는 5.153초에 ReadTimeout이 났다. 3초마다 한 줄씩 보내는 서버에는 달리기를, 다룬, 에세이의, 요약, 끝 다섯 줄을 모두 받았고 15.162초가 걸렸지만 ReadTimeout은 나지 않았다',S_RUN)
b+=TABLE(['서버','timeout','결과'],[
['30초 동안 아무것도 보내지 않는다','5','5.153초에 `ReadTimeout`'],
['3초마다 한 줄씩, 모두 15초','5','15.162초에 끝까지 받았다']])
b+=P('노트에는 "`timeout=120`이라','최대 120초 대기"라고 적혀 있습니다.','**반만 맞는 말입니다.**')
b+=P('답을 한 번에 보내는 서버라면','첫 응답까지 기다리는 시간이','그 값으로 제한됩니다.')
b+=P('답을 조금씩 흘려 보내는 서버라면','전체 시간은','그보다 길어질 수 있습니다.')
b+=P('Requests 문서의 Advanced Usage에는','연결과 읽기의 제한 시간을','따로 정하는 방법도 나옵니다.')
b+=HR()
b+=H1('9. 기다릴지, 멈출지')
b+=P('노트에는 로컬 LLM이','모델을 처음 메모리에 올릴 때','유난히 느리다고 적혀 있습니다.')
b+=IMG(14,'화_14_Ollama문서_모델이_메모리에_머무는_시간.png','Ollama 문서 FAQ의 두 항목(영어). 첫째 항목은 더 빠른 응답을 위해 모델을 미리 올려 두는 방법으로, API에 빈 요청을 보내면 된다는 내용이다. 둘째 항목은 모델을 메모리에 유지하거나 바로 내리는 방법으로, 기본값으로 모델은 5분 동안 메모리에 남았다가 내려가며 ollama stop 명령으로 바로 내릴 수 있다는 내용이다',S_OLL)
b+=P('Ollama 문서의 FAQ를 확인했습니다.','모델은 기본으로 5분 동안 메모리에 남고,','그 뒤에 내려갑니다.')
b+=P('같은 FAQ에 응답을 빠르게 하려면','모델을 미리 올려 두라는','항목도 있습니다.')
b+=P('두 항목을 이으면 이렇게 읽힙니다.','5분 넘게 쉬었다가 보낸 첫 요청에는','모델을 다시 올리는 시간이 더해집니다.')
b+=P('이 부분은 제 추론입니다.','몇 초가 걸리는지는','문서에 나와 있지 않습니다.')
b+=IMG(15,'화_15_Ollama문서_ollama_ps.png','Ollama 문서 FAQ의 "How can I tell if my model was loaded onto the GPU?" 항목(영어). ollama ps 명령으로 지금 메모리에 올라와 있는 모델을 볼 수 있다. 예시 출력에는 NAME, ID, SIZE, PROCESSOR, UNTIL 열이 있고, PROCESSOR 열은 모델이 GPU와 CPU 가운데 어디에 올라갔는지를 보여 준다',S_OLL)
b+=P('`ollama ps`는 지금 메모리에','올라와 있는 모델을 보여 주는','명령입니다.')
b+=P('문서의 예시에는 모델 이름과 크기,','GPU와 CPU 가운데 어디에 올라갔는지,','언제까지 남아 있는지가 나옵니다.')
b+=P('이 명령은 직접 실행해 보지 못했습니다.','문서에 적힌 내용만 옮깁니다.')
b+=P('노트에 적힌 대처법 세 가지를','하나씩 대조하면 이렇습니다.')
b+=TABLE(['노트에 적힌 대처법','확인한 방법','결과'],[
['끝까지 기다린다','연습용 서버로 실행','30.144초 뒤에 답이 왔다'],
['터미널에서 먼저 돌려 본다','리눅스 터미널에서 실행','traceback과 결과를 그대로 볼 수 있었다. 디버거와의 비교는 하지 못했다'],
['`ollama ps`로 모델이 올라왔는지 본다','Ollama 문서 FAQ','문서에 있는 명령이다. 직접 실행은 하지 못했다']])
b+=P('확인한 것을 묶어서','제가 보는 순서를 정리했습니다.')
b+=TABLE(['순서','볼 것','판단'],[
['1','traceback의 마지막 줄','`KeyboardInterrupt`면 코드보다 멈춘 쪽을 먼저 본다'],
['2','그 윗줄','`recv_into`면 응답을 기다리던 중이었다'],
['3','서버 쪽','서버가 켜져 있는지, 모델이 올라와 있는지 본다'],
['4','다시 실행','끝까지 기다린다. `timeout`은 넣어 둔다']])
b+=HR()
b+=H1('10. 정리')
b+=IMG(16,'화_16_정리카드.png','KeyboardInterrupt를 만났을 때 기억할 네 가지. 마지막 줄은 누가 끝냈는지: KeyboardInterrupt는 사람이 누른 중단 키로 들어온 신호다. 그 윗줄은 어디에 있었는지: recv_into는 서버의 응답을 기다리던 자리다. except Exception으로는 안 잡힌다: BaseException의 자식이다. timeout은 전체 시간이 아니다: 바이트가 오지 않는 시간의 제한이다')
b+=TABLE(['노트의 설명','확인 결과','근거'],[
['코드 버그가 아니다','맞다','같은 코드가 30초 뒤에 답을 받았다'],
['요청은 보냈고 응답을 기다리던 중이었다','맞다','traceback의 경로, 서버 기록'],
['Ctrl+C를 누르면 나는 예외다','맞다','Python 문서, SIGINT를 보낸 실행'],
['디버거의 정지 버튼을 눌러도 난다','확인 필요','공식 문서에서 찾지 못했다'],
['`timeout=120`이라 최대 120초 기다린다','반만 맞다','Requests 문서, 조금씩 보내는 서버로 한 실행'],
['traceback의 파일 이름이 `http\\client.py`다','다르다','제 실행과 CPython 소스에서는 `socket.py`'],
['모델을 처음 올릴 때 느리다','간접 근거만 있다','Ollama 문서 FAQ의 두 항목']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인(실행): 기다리는 중에 SIGINT를 받으면 `recv_into` 줄에서 `KeyboardInterrupt`가 난다. `except Exception`으로는 잡히지 않고 `except KeyboardInterrupt`로는 잡힌다. 끝까지 기다리면 같은 코드가 답을 받는다','확인(실행): 서버가 꺼져 있으면 `ConnectionError`, timeout을 넘기면 `ReadTimeout`이 난다. `timeout=5`여도 3초마다 바이트가 오면 15초짜리 응답을 끝까지 받는다','확인(공식 문서): `KeyboardInterrupt`의 뜻과 계층, SIGINT와의 관계, `timeout`의 뜻, Ollama의 기본 5분과 `ollama ps`','확인하지 못한 것: VS Code 디버거의 정지 버튼이 이 예외를 일으키는지, 그때 실제로 무엇을 눌렀는지, 그때 쓴 Python 버전, Windows에서의 출력, 실제 Ollama에서 모델을 올리는 데 걸리는 시간','제 추론: 노트의 요약에서 파일 이름 줄이 빠졌다는 것, 5분 넘게 쉰 뒤의 첫 요청에 모델을 올리는 시간이 더해진다는 것')
b+=HR()
b+=H1('알게 된 것')
b+=P('**traceback이 길어도','맨 아래 두 줄이면','무슨 일인지 알 수 있었습니다.**')
b+=P('`KeyboardInterrupt`는','코드가 틀렸다는 뜻이 아니라','밖에서 멈췄다는 기록이었습니다.')
b+=P('**`except Exception`이','모든 것을 잡는 줄은 아니었습니다.**','계층을 보고서야 알았습니다.')
b+=P('요약된 traceback의 파일 이름은','제가 확인한 소스와 달랐습니다.','원본을 그대로 남겨 두는 편이 낫겠습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Python 공식 문서 - Built-in Exceptions|https://docs.python.org/ko/3/builtins/exceptions.html]]')
b+=P('[[Python 공식 문서 - signal — 비동기 이벤트에 대한 처리기 설정|https://docs.python.org/ko/3/library/signal.html]]')
b+=P('[[Python 공식 문서 - socket (소켓 시간제한에 대한 참고 사항)|https://docs.python.org/ko/3/library/socket.html]]')
b+=P('[[Requests 문서 - Quickstart (Timeouts, Errors and Exceptions)|https://requests.readthedocs.io/en/latest/user/quickstart/]]')
b+=P('[[Requests 문서 - Advanced Usage (Timeouts)|https://requests.readthedocs.io/en/latest/user/advanced/]]')
b+=P('[[Ollama 문서 - FAQ|https://docs.ollama.com/faq]]')
b+=P('[[CPython 저장소 - Lib/socket.py (v3.13.5 태그)|https://github.com/python/cpython/blob/v3.13.5/Lib/socket.py]]')
b+=P('[[VS Code 문서 - Python debugging in VS Code|https://code.visualstudio.com/docs/python/debugging]]')
b+=P('[[debugpy 위키 - Debug configuration settings|https://github.com/microsoft/debugpy/wiki/Debug-configuration-settings]]')
b+=P('#Python #파이썬 #KeyboardInterrupt #traceback #파이썬오류 #requests #timeout #Ollama #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/tue/2026-12-15_화_Python_KeyboardInterrupt_오류_해결.html'))
print('ok')
