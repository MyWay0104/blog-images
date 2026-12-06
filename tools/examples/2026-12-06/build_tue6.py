from lib import *
# 대표 예시: 독서 노트 API. 파일 main.py(가장 작은 앱), mirror.py(받은 scope를 돌려주는 앱), notes_app.py(/notes에서 책 목록을 주는 앱), 포트 8000
T='[AI활용] FastAPI와 uvicorn 차이: 프레임워크와 서버는 왜 따로일까'
S_FA='출처: FastAPI 공식 문서 "서버를 수동으로 실행하기"(fastapi.tiangolo.com/ko/deployment/manually/), 2026-12-06 캡처'
S_UV='출처: Uvicorn 공식 문서(uvicorn.dev), 2026-12-06 캡처'
S_AS='출처: ASGI 문서 "Introduction"(asgi.readthedocs.io), 2026-12-06 캡처. 읽기 쉽게 옆 메뉴를 가렸고, 점 세 개는 중간을 생략했다는 표시입니다'
S_FF='출처: FastAPI 공식 문서 "첫걸음"(fastapi.tiangolo.com/ko/tutorial/first-steps/), 2026-12-06 캡처'
S_FC='출처: FastAPI 공식 문서 "FastAPI CLI"(fastapi.tiangolo.com/ko/fastapi-cli/), 2026-12-06 캡처. 점 세 개는 중간을 생략했다는 표시입니다'
S_RUN='리눅스 환경(Python 3.13.18, uvicorn 0.54.0)에서 실제로 실행한 명령과 출력을 옮겨 그린 화면입니다 (재구성, 실제 캡처 아님)'
S_SC='왼쪽은 curl -v로 확인한 실제 요청 줄, 오른쪽은 앱이 돌려준 실제 응답 내용입니다. 줄바꿈만 줄여 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
b=''
b+=IMG(1,'화_01_썸네일.png','대표 이미지(썸네일)')
b+=P('FastAPI 문서에서 서버를 직접 켜는 명령에는','`uvicorn main:app`이 들어 있습니다.','FastAPI가 아니라 다른 이름입니다.')
b+=P('코드는 FastAPI로 쓰는데','실행은 왜 uvicorn일까.','AI에게 이렇게 물었습니다.')
b+=Q('유비콘이랑 패스트에이피아이 관계는 뭐지? fastapi 프레임워크로 작성한 코드를 실제로는 유비콘이라는 엔진을 통해서 api 통신을 하는 개념인가?')
b+=P('이 짐작이 맞는지','공식 문서와 실행 결과로 확인했습니다.')
b+=P('결론부터 적으면,','**==짐작이 맞았습니다. FastAPI는 "요청이 오면 무엇을 할지"를 적는 프레임워크이고, uvicorn은 포트를 열고 HTTP를 주고받으며 그 코드를 불러 주는 서버 프로그램입니다. 둘 사이의 약속이 ASGI이고, 이 약속이 있어서 프레임워크와 서버를 따로 만들 수 있습니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-06','대상: uvicorn 0.54.0, Starlette 1.7.0, Python 3.13.18 (실행). FastAPI는 공식 문서만 확인했습니다','근거: FastAPI 공식 문서(한국어), Uvicorn 공식 문서(uvicorn.dev), ASGI 문서(asgi.readthedocs.io)','제 기록: 위의 질문 하나입니다','실행 화면: 리눅스 환경에서 uvicorn으로 실제 실행한 결과입니다. 이 환경에는 FastAPI가 설치돼 있지 않아 FastAPI 코드는 실행하지 못했습니다. 대신 Uvicorn 문서의 예제(프레임워크 없는 앱)와, FastAPI가 상속하는 Starlette로 쓴 앱을 실행했습니다','사용 후기가 아니라 공식 자료와 실행 결과를 맞춰 본 글입니다')
b+=HR()
b+=H1('1. 이름 셋의 정의부터')
b+=IMG(2,'화_02_FastAPI문서_ASGI_서버.png','FastAPI 문서 "서버를 수동으로 실행하기"의 ASGI 서버 항목: FastAPI는 ASGI라고 불리는 표준을 사용한다, FastAPI는 ASGI 웹 프레임워크다, FastAPI 애플리케이션을 실행하려면 Uvicorn 같은 ASGI 서버 프로그램이 필요하다. 대안 목록 Uvicorn, Hypercorn, Daphne, Granian. 아래는 "서버 머신과 서버 프로그램" 항목',S_FA)
b+=P('FastAPI 문서는 이렇게 적습니다.','"**FastAPI는 ASGI 웹 프레임워크입니다.**"')
b+=P('바로 다음 문단에서','실행에 필요한 것을 따로 짚습니다.')
b+=P('"**FastAPI 애플리케이션을 실행하기 위해','필요한 핵심 요소는','Uvicorn 같은 ASGI 서버 프로그램입니다.**"')
b+=IMG(3,'화_03_uvicorn_공식_소개.png','Uvicorn 공식 문서 첫 화면: "Uvicorn is an ASGI web server implementation for Python." ASGI 규격이 비동기 프레임워크를 위한 서버와 애플리케이션 사이의 인터페이스를 채운다는 설명, "Uvicorn currently supports HTTP/1.1, HTTP/2 and WebSockets."',S_UV)
b+=P('Uvicorn 문서의 첫 문장입니다.','"**Uvicorn은 Python용 ASGI 웹 서버 구현체다.**"')
b+=TABLE(['이름','종류','공식 문서의 설명'],[
['FastAPI','웹 프레임워크','ASGI 웹 프레임워크'],
['uvicorn','웹 서버','Python용 ASGI 웹 서버 구현체'],
['ASGI','표준(규격)','Python 웹 프레임워크와 서버를 만들기 위한 표준']])
b+=P('두 설명에 같은 단어가 들어 있습니다.','**ASGI**입니다.','프레임워크와 서버가 이 표준으로 만납니다.')
b+=IMG(4,'화_04_도식_요청이_지나가는_길.png','요청 하나가 지나가는 길: 브라우저와 uvicorn(서버 프로그램)이 HTTP로 주고받고, uvicorn과 FastAPI 앱(프레임워크로 쓴 앱)이 ASGI(scope, receive, send)로 주고받는다. uvicorn은 포트를 열고 HTTP 요청을 읽고 응답을 써서 보낸다. FastAPI 앱은 주소에 맞는 함수를 찾아 실행하고 결과를 응답 형식으로 만든다. ASGI는 프로그램이 아니라 둘 사이의 약속')
b+=P('같은 문서에 "서버"라는 말의 뜻도 나옵니다.')
b+=P('"**server라는 단어는 원격 컴퓨터와,','그 컴퓨터에서 실행 중인 프로그램(예: Uvicorn)','둘 다를 가리키는 데 사용됩니다.**"')
b+=P('이 글에서 서버는 프로그램 쪽,','곧 uvicorn을 가리킵니다.')
b+=HR()
b+=H1('2. main.py만 실행하면 아무 일도 없다')
b+=P('Uvicorn 문서의 첫 예제를 그대로 실행했습니다.','프레임워크 없이 쓴 가장 작은 앱입니다.')
b+=IMG(5,'화_05_uvicorn문서_Quickstart.png','Uvicorn 문서 Quickstart: "Let\'s create a simple ASGI application to run with Uvicorn" 아래 main.py 예제(async def app(scope, receive, send), http.response.start와 http.response.body를 send로 보낸다), "Then we can run it with Uvicorn: uvicorn main:app"',S_UV)
b+=CODE('''async def app(scope, receive, send):
    assert scope['type'] == 'http'

    await send({
        'type': 'http.response.start',
        'status': 200,
        'headers': [
            (b'content-type', b'text/plain'),
            (b'content-length', b'13'),
        ],
    })
    await send({
        'type': 'http.response.body',
        'body': b'Hello, world!',
    })''',[('scope, receive, send','#ffd43b'),("'http.response.start'",'#8ce99a'),("'http.response.body'",'#8ce99a')])
b+=BOX('**줄 단위로 보면**','`async def app(scope, receive, send)`: 인자 세 개를 받는 비동기 함수 하나. 이것이 앱의 전부다',"`assert scope['type'] == 'http'`: HTTP 요청만 받겠다는 확인",'첫 번째 `await send({...})`: 응답의 시작을 알린다. 상태 코드 200과 헤더 두 개를 담았다','두 번째 `await send({...})`: 응답 본문 `Hello, world!`를 보낸다','포트 번호도, 주소도, 서버를 켜는 코드도 없다')
b+=P('이 파일을 두 가지로 실행했습니다.')
b+=IMG(6,'화_06_터미널_python과_uvicorn_비교.png','python3 main.py는 아무것도 출력하지 않고 끝난다. uvicorn main:app --port 8000은 Started server process, Waiting for application startup, ASGI \'lifespan\' protocol appears unsupported, Application startup complete, Uvicorn running on http://127.0.0.1:8000 로그를 찍는다. curl -i http://localhost:8000/ 응답은 HTTP/1.1 200 OK, server: uvicorn, content-type: text/plain, Hello, world!. lsof 결과는 uvicorn ... TCP 127.0.0.1:8000 (LISTEN)',S_RUN)
b+=TABLE(['실행한 명령','결과'],[
['`python main.py`','아무것도 출력되지 않고 끝난다'],
['`uvicorn main:app --port 8000`','서버가 켜지고 8000번 포트에서 요청을 받는다']])
b+=P('`python main.py`는 함수를 **정의만** 하고 끝납니다.','그 함수를 불러 주는 쪽이 없기 때문입니다.')
b+=P('uvicorn으로 실행하면','서버가 켜졌다는 줄이 찍히고','요청에 응답이 돌아옵니다.')
b+=P('응답 헤더에 `server: uvicorn`이 있습니다.','8000번 포트에서 기다리는 프로그램도','`lsof`로 보면 **uvicorn**입니다.')
b+=P('앱 코드에는 이 헤더를 넣은 줄이 없습니다.','uvicorn이 붙인 것입니다.')
b+=BOX('**로그의 세 번째 줄에 대해**',"`ASGI 'lifespan' protocol appears unsupported.`는 오류가 아니라 안내입니다",'Uvicorn 문서에 따르면 lifespan(앱의 시작과 종료를 알리는 절차)은 앱이 지원할 때 자동으로 켜집니다. 이 예제는 지원하지 않아서 나온 줄입니다','Uvicorn 문서의 실행 예시에도 같은 줄이 있고, 요청은 정상으로 처리됐습니다')
b+=H2('uvicorn main:app이라는 말의 뜻')
b+=IMG(7,'화_07_FastAPI문서_import_string.png','FastAPI 문서 "서버 프로그램 실행하기": uv run uvicorn main:app --host 0.0.0.0 --port 80 실행 화면(Uvicorn running on http://0.0.0.0:80). 참고 상자: uvicorn main:app 명령어에서 main은 파일 main.py(Python module), app은 main.py 안에서 app = FastAPI() 라인으로 생성된 객체, 이는 from main import app과 동일',S_FA)
b+=TABLE(['부분','FastAPI 문서의 설명'],[
['`main`','파일 `main.py` (Python 모듈)'],
['`app`','`main.py` 안에 만들어 둔 객체'],
['`main:app`','`from main import app`과 같다']])
b+=P('uvicorn에게 "main.py에서 app을 꺼내','실행해 달라"고 말하는 것입니다.')
b+=P('문서의 명령에는 옵션이 더 붙어 있습니다.','`--host 0.0.0.0 --port 80`입니다.')
b+=P('`uvicorn --help`로 기본값을 확인했습니다.','`--host`는 `127.0.0.1`,','`--port`는 `8000`입니다.')
b+=P('옵션 없이 켜면','내 PC 안에서만 닿는 주소로 기다립니다.')
b+=HR()
b+=H1('3. uvicorn이 앱에게 건네는 것')
b+=P('인자 세 개 가운데 `scope`를 열어 봤습니다.','받은 내용을 그대로 돌려주는 앱입니다.','파일 이름은 `mirror.py`로 했습니다.')
b+=CODE('''import json


async def app(scope, receive, send):
    assert scope['type'] == 'http'

    seen = {
        'type': scope['type'],
        'http_version': scope['http_version'],
        'method': scope['method'],
        'path': scope['path'],
        'query_string': scope['query_string'].decode(),
        'server': list(scope['server']),
        'headers': [[k.decode(), v.decode()] for k, v in scope['headers']],
    }
    body = json.dumps(seen, indent=2).encode()

    await send({
        'type': 'http.response.start',
        'status': 200,
        'headers': [(b'content-type', b'application/json')],
    })
    await send({'type': 'http.response.body', 'body': body})''',[("scope['method']",'#ffd43b'),("scope['path']",'#8ce99a'),("scope['query_string']",'#74c0fc')])
b+=BOX('**줄 단위로 보면**','`seen = {...}`: `scope`에서 몇 가지 값을 골라 담는다',"`scope['method']`, `scope['path']`: 요청의 메서드와 주소","`scope['query_string'].decode()`: 물음표 뒤의 글자. 바이트로 들어오므로 글자로 바꾼다","`scope['headers']`: 헤더 목록. 이것도 바이트라서 하나씩 글자로 바꾼다",'`json.dumps(seen, indent=2).encode()`: 담은 내용을 JSON 글자로 만들고 다시 바이트로 바꾼다','마지막 두 `send`: 앞의 예제와 같다. 본문만 방금 만든 JSON이다')
b+=P('`uvicorn mirror:app`으로 켜고','요청을 하나 보냈습니다.')
b+=CODE("curl 'http://localhost:8000/notes?year=2026'")
b+=IMG(8,'화_08_요청이_scope가_되는_모습.png','왼쪽은 curl이 보낸 HTTP 요청 네 줄: GET /notes?year=2026 HTTP/1.1, Host: localhost:8000, User-Agent: curl/8.5.0, Accept: */*. 오른쪽은 앱이 받은 scope: type http, http_version 1.1, method GET, path /notes, query_string year=2026, server ["127.0.0.1", 8000], headers 세 개',S_SC)
b+=P('`curl`이 보낸 것은 글자 네 줄입니다.','앱이 받은 것은 **파이썬 dict**입니다.')
b+=P('요청 줄을 쪼개고 헤더를 읽는 일은','uvicorn이 끝낸 뒤에 건넸습니다.')
b+=IMG(9,'화_09_ASGI문서_동작_방식.png','ASGI 문서 Introduction: "ASGI is a spiritual successor to WSGI, the long-standing Python standard for compatibility between web servers, frameworks, and applications." How does ASGI work?: "ASGI is structured as a single, asynchronous callable. It takes a scope, which is a dict containing details about the specific connection, send, ... and receive ..." 예제 async def application(scope, receive, send), "allow applications to be swappable between servers"',S_AS)
b+=P('ASGI 문서는 이 구조를 이렇게 설명합니다.','"**ASGI는 하나의 비동기 호출 가능 객체로','이루어진다.**"')
b+=TABLE(['인자','ASGI 문서의 설명'],[
['`scope`','그 연결에 대한 세부 정보를 담은 dict'],
['`receive`','앱이 클라이언트에게서 이벤트 메시지를 받는 비동기 호출 가능 객체'],
['`send`','앱이 클라이언트에게 이벤트 메시지를 보내는 비동기 호출 가능 객체']])
b+=P('문서에는 이런 문장도 있습니다.','"**이 이벤트 형식이 표준의 바탕이고,','앱을 서버 사이에서 바꿔 끼울 수 있게 한다.**"')
b+=HR()
b+=H1('4. 프레임워크가 덜어 주는 일')
b+=P('앞의 두 앱은 주소를 가리지 않습니다.','어떤 주소로 요청해도 같은 일을 합니다.')
b+=P('주소마다 다른 일을 시키려면','`scope`의 `path`를 보고 직접 나눠야 합니다.','이 일을 대신해 주는 것이 프레임워크입니다.')
b+=P('FastAPI는 이 환경에 설치돼 있지 않아','FastAPI의 바탕인 Starlette로 확인했습니다.','파일 이름은 `notes_app.py`입니다.')
b+=CODE('''from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route

NOTES = [
    {"title": "달리기를 다룬 에세이"},
    {"title": "파이썬 입문서"},
]


async def notes(request):
    return JSONResponse(NOTES)


app = Starlette(routes=[Route("/notes", notes)])''',[('Route("/notes", notes)','#ffd43b'),('JSONResponse(NOTES)','#8ce99a')])
b+=BOX('**줄 단위로 보면**','`NOTES = [...]`: 돌려줄 책 목록. 평범한 파이썬 목록이다','`async def notes(request)`: 요청을 받아 `JSONResponse(NOTES)`를 돌려주는 함수. `send`를 직접 부르지 않는다','`Route("/notes", notes)`: `/notes` 주소에 이 함수를 연결한다','`app = Starlette(routes=[...])`: 연결 목록을 가진 앱 객체. uvicorn이 실행할 대상이다')
b+=IMG(10,'화_10_터미널_프레임워크_앱_응답.png','uvicorn notes_app:app --port 8000 실행 로그: GET /notes 200 OK, GET /nope 404 Not Found, POST /notes 405 Method Not Allowed. curl -i http://localhost:8000/notes 응답은 HTTP/1.1 200 OK, server: uvicorn, content-type: application/json, 책 목록 JSON. /nope는 404 Not Found, POST /notes는 405 Method Not Allowed와 allow: HEAD, GET',S_RUN)
b+=TABLE(['보낸 요청','응답','누가 정했나'],[
['`GET /notes`','200, 책 목록 JSON','제가 쓴 함수'],
['`GET /nope`','404 Not Found','프레임워크. 연결된 함수가 없는 주소다'],
['`POST /notes`','405 Method Not Allowed','프레임워크. GET만 연결돼 있다']])
b+=P('404와 405는 제가 쓴 코드가 아닙니다.','프레임워크가 알아서 응답했습니다.')
b+=P('세 응답 모두 `server: uvicorn`이 찍혀 있습니다.','**앱이 바뀌어도 서버는 그대로입니다.**')
b+=IMG(11,'화_11_FastAPI문서_첫걸음.png','FastAPI 문서 "첫걸음" 1단계: from fastapi import FastAPI, app = FastAPI(), @app.get("/") async def root(): return {"message": "Hello World"}. 기술 세부사항 상자: "FastAPI는 Starlette를 직접 상속하는 클래스입니다. FastAPI로 Starlette의 모든 기능을 사용할 수 있습니다."',S_FF)
b+=P('FastAPI 문서의 첫 예제입니다.','함수 위에 `@app.get("/")`를 붙여','주소와 함수를 연결합니다.')
b+=P('바로 아래에 이런 설명이 있습니다.','"**FastAPI는 Starlette를 직접 상속하는 클래스입니다.**"')
b+=P('Starlette 앱 객체가 어떤 모양으로 불리는지','한 줄로 확인했습니다.')
b+=CODE('''$ python3 -c "import inspect; from starlette.applications import Starlette; print(inspect.signature(Starlette.__call__))"
(self, scope: 'Scope', receive: 'Receive', send: 'Send') -> 'None\'''',[("scope: 'Scope', receive: 'Receive', send: 'Send'",'#ffd43b')])
b+=BOX('**줄 단위로 보면**','`inspect.signature(...)`: 함수가 어떤 인자를 받는지 보여 주는 Python 표준 기능','`Starlette.__call__`: 앱 객체를 함수처럼 부를 때 실행되는 부분','출력의 `scope`, `receive`, `send`: 2번에서 본 함수와 같은 인자 세 개다')
b+=P('프레임워크로 만든 앱도','서버가 보기에는 같은 모양입니다.')
b+=IMG(12,'화_12_도식_역할_나누기.png','요청 하나를 처리하는 여섯 단계와 담당: 1 포트를 열고 연결을 기다린다(uvicorn), 2 HTTP 요청을 읽어 scope로 만든다(uvicorn), 3 앱을 부른다 app(scope, receive, send)(uvicorn), 4 주소와 메서드에 맞는 함수를 찾는다(프레임워크), 5 내 함수를 실행하고 결과를 응답으로 만든다(프레임워크), 6 응답을 HTTP로 써서 보낸다(uvicorn)')
b+=HR()
b+=H1('5. 그래서 무엇으로 실행하나')
b+=IMG(13,'화_13_FastAPI문서_CLI.png','FastAPI 문서 "FastAPI CLI": 프로덕션에서는 fastapi dev 대신 fastapi run을 사용한다, "내부적으로 FastAPI CLI는 고성능의, 프로덕션에 적합한 ASGI 서버인 Uvicorn을 사용합니다". fastapi dev는 개발 모드, auto-reload 활성화, 127.0.0.1에서 연결을 대기. fastapi run은 프로덕션 모드, auto-reload 비활성화, 0.0.0.0에서 연결을 대기',S_FC)
b+=P('FastAPI 문서는 `uvicorn`보다','`fastapi`라는 명령을 먼저 소개합니다.','그렇다고 uvicorn이 빠진 것은 아닙니다.')
b+=P('"**내부적으로 FastAPI CLI는','ASGI 서버인 Uvicorn을 사용합니다.**"')
b+=TABLE(['명령','문서의 설명','기다리는 주소'],[
['`fastapi dev`','개발 모드. 코드가 바뀌면 서버를 자동으로 다시 불러온다. 개발 환경에서만 쓴다','`127.0.0.1`'],
['`fastapi run`','프로덕션 모드. 자동으로 다시 불러오지 않는다','`0.0.0.0`'],
['`uvicorn main:app`','ASGI 서버를 직접 실행하는 방법','기본값 `127.0.0.1`. `--host`로 바꾼다']])
b+=P('어느 명령으로 켜도','포트를 열고 요청을 받는 것은 uvicorn입니다.')
b+=BOX('**확인 범위**','`fastapi dev`와 `fastapi run`은 문서로만 확인했습니다. 실행해 보지는 못했습니다','문서에 실린 두 명령의 실행 화면에는 모두 "Uvicorn running on ..." 줄이 나옵니다')
b+=HR()
b+=H1('6. 왜 따로 만들었을까')
b+=P('FastAPI 문서는 Uvicorn 말고도','ASGI 서버를 세 개 더 적어 둡니다.')
b+=TABLE(['ASGI 서버','FastAPI 문서의 설명'],[
['Uvicorn','고성능 ASGI 서버'],
['Hypercorn','HTTP/2 및 Trio 등 여러 기능과 호환되는 ASGI 서버'],
['Daphne','Django Channels를 위해 만들어진 ASGI 서버'],
['Granian','Python 애플리케이션을 위한 Rust HTTP 서버']])
b+=P('약속이 하나로 정해져 있으니','서버를 만드는 쪽과 프레임워크를 만드는 쪽이','서로를 몰라도 됩니다.')
b+=P('이번에 uvicorn 하나로','앱 세 개를 실행한 것이 한쪽 방향의 예입니다.')
b+=P('반대 방향, 곧 같은 앱을','다른 서버로 실행하는 것은','확인하지 못했습니다.')
b+=P('ASGI 문서는 이 표준의 목표를','앞선 표준인 WSGI에 빗대어 적습니다.')
b+=P('"**WSGI는 Python 웹 분야에','훨씬 많은 자유와 혁신을 가져왔고,','ASGI의 목표는 이것을','비동기 Python으로 이어 가는 것이다.**"')
b+=HR()
b+=H1('7. 정리')
b+=IMG(14,'화_14_정리카드.png','정리 카드: FastAPI는 프레임워크다(요청이 오면 무엇을 할지 적는 도구), uvicorn은 서버 프로그램이다(포트를 열고 HTTP를 주고받으며 앱을 불러 준다), ASGI는 둘 사이의 약속이다(app(scope, receive, send)), uvicorn main:app의 뜻(main.py에서 app을 꺼내 실행). fastapi dev와 fastapi run도 안에서는 Uvicorn을 쓴다')
b+=TABLE(['제 질문','확인한 것'],[
['FastAPI와 uvicorn의 관계는?','FastAPI는 프레임워크, uvicorn은 서버 프로그램이다. ASGI라는 표준으로 만난다'],
['FastAPI로 쓴 코드를 uvicorn이라는 엔진으로 실행하는 개념인가?','그렇다. uvicorn이 포트를 열고 요청을 읽어 앱을 부른다. `fastapi` 명령도 안에서 Uvicorn을 쓴다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','공식 문서로 확인: FastAPI·Uvicorn·ASGI의 정의, `main:app`의 뜻, `fastapi dev`와 `fastapi run`의 차이, FastAPI가 Starlette를 상속한다는 점, 다른 ASGI 서버의 이름','직접 실행해 확인: `python main.py`와 `uvicorn main:app`의 차이, 응답 헤더의 `server: uvicorn`, `scope`에 담긴 내용, Starlette 앱의 200·404·405 응답, `Starlette.__call__`의 인자','확인하지 못함: FastAPI 코드의 실제 실행(이 환경에 설치돼 있지 않음), `fastapi dev`와 `fastapi run`의 실제 실행, Hypercorn 같은 다른 서버로의 실행, Windows에서의 실행','FastAPI가 Starlette 위에 더하는 기능(입력 검증, 자동 문서 등)은 이 글에서 다루지 않았습니다')
b+=HR()
b+=H1('알게 된 것')
b+=P('**"엔진"이라는 짐작은 맞았습니다.**','그 엔진이 하는 일을 나눠 보니 네 가지였습니다.','포트를 열고, HTTP를 읽고, 앱을 부르고,','응답을 써서 보냅니다.')
b+=P('**앱은 혼자서는 요청을 받지 못했습니다.**','함수와 객체를 만들어 둘 뿐이고,','불러 주는 서버가 있어야 움직였습니다.')
b+=P('**둘을 잇는 것은 인자 세 개였습니다.**','`scope`, `receive`, `send`.','이 모양만 맞으면 서버도 앱도 바꿔 끼울 수 있습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[FastAPI 공식 문서 - 서버를 수동으로 실행하기|https://fastapi.tiangolo.com/ko/deployment/manually/]]')
b+=P('[[FastAPI 공식 문서 - FastAPI CLI|https://fastapi.tiangolo.com/ko/fastapi-cli/]]')
b+=P('[[FastAPI 공식 문서 - 첫걸음|https://fastapi.tiangolo.com/ko/tutorial/first-steps/]]')
b+=P('[[Uvicorn 공식 문서|https://uvicorn.dev/]]')
b+=P('[[Uvicorn 공식 문서 - ASGI|https://uvicorn.dev/concepts/asgi/]]')
b+=P('[[Uvicorn 공식 문서 - Lifespan|https://uvicorn.dev/concepts/lifespan/]]')
b+=P('[[ASGI 문서 - Introduction|https://asgi.readthedocs.io/en/latest/introduction.html]]')
b+=P('#FastAPI #uvicorn #ASGI #Starlette #파이썬웹서버 #웹프레임워크 #백엔드입문 #웹개발입문 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/tue/2026-12-08_화_FastAPI와_uvicorn_차이.html'))
print('ok')
