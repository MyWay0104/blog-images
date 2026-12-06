from lib import *
# 대표 예시: 폴더 reading-notes, 파일 index.html(독서 노트 페이지)과 notes.json(책 목록), 포트 8000, 주소 http://localhost:8000
T='[AI활용] Nginx란? 웹서버가 필요한 이유와 localhost와의 차이'
S_MDN='출처: MDN Web Docs "웹 서버란 무엇일까?"(developer.mozilla.org), 2026-12-06 캡처'
S_RUN='리눅스 환경(Python 3.13.18)에서 실제로 실행한 명령과 출력을 옮겨 그린 화면입니다 (재구성, 실제 캡처 아님). 서버는 기록을 파일로 받으려고 백그라운드로 실행했고, 화면에는 터미널 창으로 나눠 옮겼습니다'
S_RD='예제 index.html을 Chromium 158로 실제 렌더링한 화면에 탭과 주소 표시줄을 그려 넣었습니다 (주소 표시줄은 재구성). 콘솔 오류와 서버 기록은 실제 출력입니다'
S_PY='출처: Python 공식 문서 "http.server"(docs.python.org/ko/3/library/http.server.html), 3.15.2 문서, 2026-12-06 캡처'
S_NG='출처: nginx.org 첫 화면(nginx.org/en/), 2026-12-06 캡처'
S_NGB='출처: nginx.org "Beginner\'s Guide"(nginx.org/en/docs/beginners_guide.html), 2026-12-06 캡처. 읽기 쉽게 옆 메뉴를 가리고 본문 폭을 넓혔고, 점 세 개는 중간을 생략했다는 표시입니다'
S_VT='출처: Vite 공식 문서 "정적 웹 페이지로 배포하기"(ko.vite.dev/guide/static-deploy), 2026-12-06 캡처'
b=''
b+=IMG(1,'월_01_썸네일.png','대표 이미지(썸네일)')
b+=P('AI에게 웹 개발 기술 조합을','하나씩 물어보던 중이었습니다.','처음 듣는 이름이 나왔습니다.')
b+=Q('nginx는 뭐야? 처음들어봐')
b+=P('웹 서버라는 답을 들었지만','질문은 오히려 늘었습니다.')
b+=Q('웹서버는 왜 필요한거야? http 없는 로컬호스트랑 어떤 차이가 있는건지 상세히 알려줘')
b+=Q('그러면 이 “서버” 라는 개념이 대체 뭘까? 물리적인 내 pc가 아니라 따로 형성된 가상의 공간인가?')
b+=P('지금 다시 읽어 보면','이 질문에는 전제가 두 개 깔려 있습니다.')
b+=P('localhost에는 HTTP가 없다는 것,','그리고 서버는 내 PC와는 다른','어떤 공간이라는 것입니다.')
b+=P('공식 문서를 읽고 직접 실행해 보니','둘 다 사실과 달랐습니다.')
b+=P('결론부터 적으면,','**==서버는 장소가 아니라, 요청을 기다렸다가 응답하는 프로그램입니다. localhost는 그 프로그램이 내 PC 안에 있을 때 쓰는 주소이고, 여기에도 HTTP가 그대로 오갑니다. Nginx는 그 서버 역할을 맡는 프로그램의 하나로, 파일을 내주는 일과 요청을 뒤쪽 서버로 넘기는 일을 합니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-06','대상: nginx(nginx.org 문서), Python http.server(문서는 3.15.2, 실행은 3.13.18), Chromium 158','근거: MDN, nginx.org, Python 공식 문서, Vite 공식 문서(한국어), IETF RFC 6761·RFC 1122, WHATWG Fetch 표준','제 기록: 위의 질문 세 개가 전부입니다. Nginx를 설치해서 써 본 적은 없습니다. 그래서 Nginx 부분은 사용 후기가 아니라 공식 문서의 예제를 읽고 정리한 것입니다','실행 화면: Python에 들어 있는 http.server와 Chromium을 리눅스 환경에서 실제로 실행한 결과입니다. Windows에서 달라지는 부분은 본문에 따로 적었습니다')
b+=HR()
b+=H1('1. 서버는 장소가 아니라 역할이다')
b+=IMG(2,'월_02_MDN_웹_서버란.png','MDN "웹 서버란 무엇일까?"의 요약: "웹 서버"는 하드웨어, 소프트웨어 혹은 두 개가 같이 동작하는 것을 의미할 수 있다. 하드웨어 측면에서는 웹 서버 소프트웨어와 파일들을 저장하는 컴퓨터, 소프트웨어 측면에서는 HTTP 서버. 아래 그림은 Browser가 HTTP Request를 보내고 Web server 안의 HTTP server가 Files를 읽어 HTTP Response를 돌려주는 모습',S_MDN)
b+=P('MDN은 웹 서버를 이렇게 설명합니다.','"**웹 서버는 하드웨어, 소프트웨어 혹은','두 개가 같이 동작하는 것을 의미할 수 있습니다.**"')
b+=TABLE(['뜻','MDN의 설명'],[
['하드웨어','웹 서버 소프트웨어와 웹 사이트의 파일들을 저장하는 컴퓨터'],
['소프트웨어','HTTP 서버. 브라우저의 요청을 받아, 요청된 문서를 HTTP로 보내 주는 프로그램']])
b+=P('제 질문의 답이 여기 있었습니다.','서버는 가상의 공간이 아닙니다.','**프로그램이거나, 그 프로그램이 돌고 있는 컴퓨터**입니다.')
b+=P('그렇다면 내 PC도 서버가 될 수 있습니다.','서버 프로그램을 켜기만 하면 됩니다.')
b+=P('Python에는 간단한 HTTP 서버가 들어 있습니다.','독서 노트 폴더 `reading-notes`에서','이렇게 켰습니다.')
b+=CODE('python -m http.server 8000 --bind 127.0.0.1',[('http.server','#8ce99a'),('8000','#ffd43b'),('--bind 127.0.0.1','#74c0fc')])
b+=BOX('**줄 단위로 보면**','`python -m http.server`: Python에 들어 있는 `http.server` 모듈을 실행한다. 지금 있는 폴더의 파일을 HTTP로 내주는 서버가 켜진다','`8000`: 요청을 기다릴 포트 번호. 적지 않아도 기본값이 8000이다','`--bind 127.0.0.1`: 이 주소로 들어오는 요청만 받는다. 4번에서 다시 다룹니다','실행한 환경은 리눅스라서 `python` 자리에 `python3`라고 적었습니다')
b+=IMG(3,'월_03_터미널_서버_켜기.png','터미널 1: cd /work/reading-notes 후 python3 -m http.server 8000 --bind 127.0.0.1 실행, "Serving HTTP on 127.0.0.1 port 8000 (http://127.0.0.1:8000/) ..." 출력. 터미널 2: lsof -iTCP:8000 -sTCP:LISTEN -n -P 실행 결과 python3 574 root ... TCP 127.0.0.1:8000 (LISTEN)',S_RUN)
b+=P('켜자마자 한 줄이 찍힙니다.','"127.0.0.1의 8000번 포트에서','HTTP를 내주는 중"이라는 뜻입니다.')
b+=P('다른 터미널에서 8000번 포트를 확인하니','**python3라는 프로그램 하나가','기다리는 중(LISTEN)**이라고 나옵니다.')
b+=P('이것이 서버의 실체입니다.','특별한 공간이 아니라','PC에서 돌고 있는 프로그램 하나입니다.')
b+=TABLE(['용어','뜻'],[
['클라이언트','요청을 보내는 쪽. 브라우저가 대표적이다'],
['서버','요청을 기다렸다가 응답하는 쪽. 여기서는 방금 켠 Python 프로그램'],
['포트','한 컴퓨터 안에서 통신의 끝점을 구분하는 번호. HTTP의 기본 포트는 80이다 (MDN 용어 사전)']])
b+=BOX('**Windows에서 확인하려면**','`lsof`는 리눅스와 macOS에서 쓰는 명령입니다','Microsoft 문서에 따르면 Windows의 `netstat`은 `-a`를 붙이면 컴퓨터가 수신 대기하는 포트를, `-o`를 붙이면 프로세스 ID를 함께 보여 줍니다','Windows에서 직접 실행해 확인하지는 못했습니다')
b+=HR()
b+=H1('2. localhost에도 HTTP가 있다')
b+=P('제 질문에는 "http 없는 로컬호스트"라는','말이 있었습니다.')
b+=P('그런데 브라우저에 적는 주소는','`http://localhost:8000`입니다.','맨 앞이 http입니다.')
b+=P('정말 HTTP가 오가는지','`curl`로 요청을 보내 봤습니다.')
b+=CODE('curl -i http://localhost:8000/notes.json',[('-i','#ffd43b'),('localhost:8000','#8ce99a')])
b+=BOX('**줄 단위로 보면**','`curl`: 터미널에서 HTTP 요청을 보내는 프로그램. 브라우저 대신 쓴 클라이언트다','`-i`: 응답 본문만이 아니라 응답 헤더까지 보여 달라는 옵션','`http://localhost:8000/notes.json`: 내 PC의 8000번 포트에서 기다리는 서버에게 `notes.json`을 달라는 주소','Windows PowerShell 5.1에는 `curl`이 `Invoke-WebRequest`의 별칭으로 들어 있다고 Microsoft 문서에 적혀 있습니다. 같은 결과를 보려면 `curl.exe`라고 적어야 할 수 있습니다 (직접 확인하지는 못했습니다)')
b+=IMG(4,'월_04_터미널_HTTP_요청과_응답.png','curl -i http://localhost:8000/notes.json 실행 결과: HTTP/1.0 200 OK, Server: SimpleHTTP/0.6 Python/3.13.18, Content-type: application/json, Content-Length: 85, 빈 줄 뒤에 책 제목 두 개가 든 JSON. 서버 쪽 기록은 127.0.0.1 - - "GET /notes.json HTTP/1.1" 200 -. 서버를 끈 뒤 같은 요청은 curl: (7) Failed to connect to localhost port 8000 ... Couldn\'t connect to server',S_RUN)
b+=TABLE(['응답의 줄','뜻'],[
['`HTTP/1.0 200 OK`','HTTP 응답의 첫 줄. 200은 성공이다. Python 문서에 따르면 이 서버는 기본으로 HTTP/1.0 규격을 따른다'],
['`Server: SimpleHTTP/0.6 Python/3.13.18`','응답한 서버 프로그램의 이름. 방금 켠 Python 서버다'],
['`Content-type: application/json`','본문이 JSON이라는 표시'],
['`Content-Length: 85`','본문의 크기. 85바이트'],
['빈 줄 아래','본문. `notes.json` 파일의 내용 그대로다']])
b+=P('서버 쪽 터미널에도 기록이 남았습니다.','`"GET /notes.json HTTP/1.1" 200`','127.0.0.1에서 온 GET 요청에','200으로 응답했다는 뜻입니다.')
b+=P('**localhost에서도 HTTP 요청과 응답이','그대로 오갑니다.**','상대가 내 PC 안에 있을 뿐입니다.')
b+=P('서버를 끄고 같은 요청을 보내면','"서버에 연결할 수 없다"는 오류가 납니다.')
b+=P('localhost라는 주소는 그대로인데','**기다리는 프로그램이 없기 때문**입니다.')
b+=P('그러면 localhost는 무엇일까요.')
b+=BOX('**인터넷 표준 문서의 설명**','RFC 6761: localhost라는 이름은 언제나 loopback 주소로 풀린다고 가정해도 된다','RFC 1122: 127로 시작하는 주소는 호스트 내부의 loopback 주소이고, 호스트 밖에 나타나서는 안 된다','풀어 쓰면, localhost는 **내 PC가 자기 자신에게 보내는 주소**입니다')
b+=IMG(5,'월_05_도식_세_가지_주소.png','같은 index.html을 여는 세 가지 주소. 1) file:///work/reading-notes/index.html: 브라우저가 디스크에서 직접 읽는다, HTTP 없음, 서버 없음. 2) http://localhost:8000/index.html: 내 PC 안에서 브라우저와 서버 프로그램이 HTTP 요청과 응답을 주고받는다. 3) http://서버 주소/index.html: 내 PC의 브라우저와 서버 컴퓨터의 서버 프로그램이 네트워크를 지나 HTTP를 주고받는다')
b+=TABLE(['주소','응답하는 쪽','HTTP'],[
['`file:///.../index.html`','없다. 브라우저가 디스크에서 직접 읽는다','쓰지 않는다'],
['`http://localhost:8000`','내 PC에서 켜 둔 서버 프로그램','쓴다'],
['`http://서버 주소`','다른 컴퓨터에서 도는 서버 프로그램','쓴다']])
b+=P('HTTP가 없는 것은 1번,','파일을 직접 여는 경우입니다.')
b+=P('localhost는 2번입니다.','3번과 하는 일이 같고,','서버 프로그램이 도는 컴퓨터만 다릅니다.')
b+=HR()
b+=H1('3. 파일을 직접 열면 생기는 일')
b+=P('1번과 2번의 차이를','같은 파일로 확인했습니다.')
b+=P('독서 노트 페이지입니다.','책 목록을 `notes.json`에서 읽어 와','화면에 채웁니다.')
b+=CODE('''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <title>독서 노트</title>
</head>
<body>
  <h1>이번 달 읽은 책</h1>
  <ul id="list"><li>불러오는 중...</li></ul>
  <script>
    const list = document.querySelector('#list');
    fetch('notes.json')
      .then(res => res.json())
      .then(notes => {
        list.innerHTML = notes.map(n => '<li>' + n.title + '</li>').join('');
      })
      .catch(err => {
        list.innerHTML = '<li>불러오지 못했습니다: ' + err.message + '</li>';
      });
  </script>
</body>
</html>''',[("fetch('notes.json')",'#ffd43b'),('.catch','#ffa8a8'),('<ul id="list">','#8ce99a')])
b+=BOX('**줄 단위로 보면**','`<ul id="list">`: 책 목록이 들어갈 자리. 처음에는 "불러오는 중..."이 적혀 있다','`const list = document.querySelector(\'#list\')`: 그 자리를 찾아 `list`라는 이름으로 잡아 둔다',"`fetch('notes.json')`: 같은 폴더의 `notes.json`을 달라고 **요청**한다",'`.then(res => res.json())`: 응답이 오면 JSON으로 읽는다','`.then(notes => { ... })`: 읽은 목록으로 `<li>` 줄을 만들어 화면에 넣는다','`.catch(err => { ... })`: 요청이 실패하면 "불러오지 못했습니다"와 오류 내용을 화면에 적는다')
b+=P('`notes.json`에는 책 두 권이 들어 있습니다.')
b+=CODE('''[
  {"title": "달리기를 다룬 에세이"},
  {"title": "파이썬 입문서"}
]''')
b+=IMG(6,'월_06_브라우저_파일과_서버_비교.png','같은 index.html을 두 주소로 연 화면. 왼쪽 file:///work/reading-notes/index.html: 목록에 "불러오지 못했습니다: Failed to fetch", 콘솔 오류 "Fetch API cannot load file:///work/reading-notes/notes.json. URL scheme "file" is not supported." 오른쪽 localhost:8000/index.html: 목록에 달리기를 다룬 에세이, 파이썬 입문서. 서버 기록에 GET /index.html 200, GET /notes.json 200',S_RD)
b+=P('파일을 직접 열면','목록 자리에 "Failed to fetch"가 뜹니다.','콘솔에는 이런 오류가 찍혔습니다.')
b+=CODE('''Fetch API cannot load file:///work/reading-notes/notes.json.
URL scheme "file" is not supported.''',[('URL scheme "file" is not supported.','#ffa8a8')])
b+=P('"file이라는 주소 방식은','지원하지 않는다"는 뜻입니다.')
b+=P('브라우저가 따르는 Fetch 표준에도','file: 주소는 아직 정해 둔 것이 없고,','**확실하지 않으면 네트워크 오류를 돌려주라**고','적혀 있습니다.')
b+=P('서버를 켜고 `http://localhost:8000`으로 열면','같은 파일인데 목록이 채워집니다.')
b+=P('서버 기록에는 요청이 두 줄 찍혔습니다.','`index.html` 한 번, `notes.json` 한 번입니다.')
b+=P('**페이지가 무언가를 요청하는 순간,','받아 줄 서버 프로그램이 필요해집니다.**','웹 서버가 필요한 첫 번째 이유입니다.')
b+=BOX('**확인 범위**','Chromium 158에서 확인한 결과입니다','다른 브라우저에서는 오류 문구나 동작이 다를 수 있습니다. 확인하지 못했습니다')
b+=HR()
b+=H1('4. localhost는 내 PC 안에서만 닿는다')
b+=P('그러면 localhost로 켠 서버를','다른 사람에게 그대로 보여 줄 수 있을까요.')
b+=IMG(7,'월_07_Python문서_명령줄_옵션.png','Python 문서 http.server의 Command-line interface: python -m http.server [OPTIONS] [port], "The server listens to port 8000 by default", -b/--bind <address>: "By default, the server binds itself to all interfaces", 예시 python -m http.server --bind 127.0.0.1은 localhost에만 바인딩',S_PY)
b+=P('Python 문서의 `--bind` 설명입니다.','"**기본적으로 서버는','모든 인터페이스에 바인딩한다.**"')
b+=P('예시로 나온 `--bind 127.0.0.1`은','"localhost에만 바인딩한다"고 적혀 있습니다.')
b+=P('바인딩은 서버가','어느 주소로 들어오는 요청을 받을지','정하는 일입니다.')
b+=P('두 가지로 켜서 비교했습니다.','실행한 컴퓨터에는 주소가 두 개 있습니다.')
b+=TABLE(['주소','뜻'],[
['`127.0.0.1`','자기 자신을 가리키는 loopback 주소. localhost가 이 주소로 풀린다'],
['`192.0.2.2`','이 컴퓨터가 네트워크 쪽으로 가진 주소']])
b+=IMG(8,'월_08_터미널_듣는_주소_비교.png','--bind 127.0.0.1로 켰을 때: lsof 결과 TCP 127.0.0.1:8000 (LISTEN), curl -i http://192.0.2.2:8000/notes.json은 Failed to connect ... Couldn\'t connect to server. --bind 0.0.0.0으로 켰을 때: lsof 결과 TCP *:8000 (LISTEN), 같은 curl 요청에 HTTP/1.0 200 OK. 서버 기록에 192.0.2.2 - - "GET /notes.json HTTP/1.1" 200 -',S_RUN)
b+=TABLE(['서버를 켠 방법','기다리는 주소','192.0.2.2로 보낸 요청'],[
['`--bind 127.0.0.1`','`127.0.0.1:8000`','연결 실패'],
['`--bind 0.0.0.0`','`*:8000` (모든 주소)','200 OK']])
b+=P('**127.0.0.1로만 기다리는 서버는','같은 컴퓨터의 다른 주소로 온 요청도','받지 않았습니다.**')
b+=P('localhost 주소로는','내 PC 밖에서 들어올 길이 없습니다.')
b+=BOX('**확인된 것과 확인하지 못한 것**','확인: 같은 컴퓨터가 가진 두 주소로 요청을 보내 비교했습니다','확인하지 못함: 다른 PC에서 실제로 접속해 보는 것. 방화벽이나 공유기 설정 같은 조건이 더 있을 수 있습니다','참고: `--bind`를 빼고 켜면 `0.0.0.0`, 곧 모든 주소로 기다렸습니다. 내 PC에서만 쓸 서버라면 `--bind 127.0.0.1`을 붙여 두는 편이 낫다는 것이 제 판단입니다')
b+=HR()
b+=H1('5. 그래서 Nginx는 무엇인가')
b+=IMG(9,'월_09_nginx_공식_소개.png','nginx.org 첫 화면: nginx ("engine x") is an HTTP web server, reverse proxy, content cache, load balancer, TCP/UDP proxy server, and mail proxy server. 아래에 the world\'s most popular web server [Netcraft], Basic HTTP server features 목록(Serving static and index files, Accelerated reverse proxying with caching; load balancing and fault tolerance)',S_NG)
b+=P('nginx.org의 첫 문장입니다.','"**nginx는 HTTP 웹 서버, 리버스 프록시,','콘텐츠 캐시, 로드 밸런서,','TCP/UDP 프록시 서버, 메일 프록시 서버다.**"')
b+=P('읽는 법은 "엔진 엑스"입니다.','같은 문장에 `("engine x")`라고 적혀 있습니다.')
b+=P('맨 앞이 **HTTP 웹 서버**입니다.','앞에서 켠 Python 서버와 뼈대가 같습니다.','요청을 기다렸다가 응답하는 프로그램입니다.')
b+=P('여기서 제 질문을 다시 보면','"localhost와 웹 서버의 차이"는','짝이 맞지 않는 비교였습니다.')
b+=TABLE(['말','무엇에 대한 답인가'],[
['localhost','서버 프로그램이 **어디에** 있는가. 내 PC 안'],
['웹 서버 (Nginx 등)','**어떤 프로그램**이 응답하는가']])
b+=P('이 글에서는 여섯 가지 가운데 앞의 둘,','웹 서버와 리버스 프록시만 봅니다.')
b+=H2('5-1. 파일을 내주는 일')
b+=IMG(10,'월_10_nginx문서_정적_파일_설정.png','nginx Beginner\'s Guide의 Serving Static Content: "An important web server task is serving out files (such as images or static HTML pages)". 완성된 설정은 server 블록 안에 location / { root /data/www; }와 location /images/ { root /data; }. "This is already a working configuration of a server that listens on the standard port 80 and is accessible on the local machine at http://localhost/"',S_NGB)
b+=P('입문 문서는 이렇게 시작합니다.','"**웹 서버의 중요한 일 하나는','파일을 내주는 것이다.**"')
b+=P('문서에 실린 설정입니다.')
b+=CODE('''server {
    location / {
        root /data/www;
    }

    location /images/ {
        root /data;
    }
}''',[('location','#8ce99a'),('root','#ffd43b')])
b+=BOX('**줄 단위로 보면**','`server { ... }`: 서버 하나의 설정 묶음','`location / { root /data/www; }`: 요청 주소를 `/data/www` 뒤에 붙여 그 파일을 찾아 응답한다. 문서의 예로는 `/some/example.html` 요청에 `/data/www/some/example.html` 파일을 보낸다','`location /images/ { root /data; }`: 주소가 `/images/`로 시작하는 요청은 `/data` 뒤에 붙여 찾는다. `/images/example.png` 요청이면 `/data/images/example.png`다','두 블록에 모두 맞는 요청은 더 길게 일치하는 쪽이 맡는다','파일이 없으면 404 오류를 응답한다','포트를 적지 않았으므로 표준 포트 80에서 기다린다')
b+=P('3번에서 Python 서버가 한 일과 같습니다.','폴더의 파일을 HTTP로 내주는 일입니다.')
b+=P('눈에 띄는 문장이 하나 더 있습니다.','이 설정만으로 "**로컬 컴퓨터에서','`http://localhost/`로 접속할 수 있다**"는','대목입니다.')
b+=P('Nginx도 내 PC에서 켜면','주소는 localhost입니다.','둘이 서로 다른 축이라는 것을','문서가 그대로 보여 줍니다.')
b+=H2('5-2. 요청을 뒤쪽 서버로 넘기는 일')
b+=IMG(11,'월_11_nginx문서_프록시_설정.png','nginx Beginner\'s Guide의 Setting Up a Simple Proxy Server: "One of the frequent uses of nginx is setting it up as a proxy server, which means a server that receives requests, passes them to the proxied servers, retrieves responses from them, and sends them to the clients." 설정은 location / { proxy_pass http://localhost:8080; }와 location /images/ { root /data; }',S_NGB)
b+=P('문서의 설명입니다.','"**프록시 서버는 요청을 받아','뒤쪽 서버에 넘기고,','응답을 받아 클라이언트에게 보내는 서버다.**"')
b+=CODE('''server {
    location / {
        proxy_pass http://localhost:8080;
    }

    location /images/ {
        root /data;
    }
}''',[('proxy_pass','#ffd43b'),('location','#8ce99a'),('root','#74c0fc')])
b+=BOX('**줄 단위로 보면**','`location / { proxy_pass http://localhost:8080; }`: 그 밖의 모든 요청은 8080번 포트에서 기다리는 다른 서버에 넘긴다','`proxy_pass`: 넘겨받을 서버의 프로토콜, 이름, 포트를 적는 지시어','`location /images/ { root /data; }`: 이미지 요청은 넘기지 않고 Nginx가 폴더에서 직접 꺼내 준다')
b+=IMG(12,'월_12_도식_Nginx의_두_가지_일.png','브라우저는 Nginx(80번 포트)하고만 요청과 응답을 주고받는다. Nginx는 주소가 /images/로 시작하는 요청은 디스크의 /data/images/ 폴더에서 파일을 꺼내 직접 응답하고(1. 정적 파일 서빙), 그 밖의 모든 요청은 proxy_pass http://localhost:8080 설정대로 8080번 포트의 다른 서버에 넘긴 뒤 받은 응답을 돌려준다(2. 프록시)')
b+=P('브라우저는 Nginx하고만 주고받습니다.','주소도 포트도 하나만 압니다.')
b+=P('소개 문장에서는 이 역할을','"리버스 프록시"라고 부릅니다.')
b+=P('이 구조를 웹 서비스에 대입하면','이렇게 나눌 수 있습니다.','(여기는 예제를 바탕으로 한 제 추론입니다.)')
b+=TABLE(['요청','Nginx가 하는 일'],[
['화면 파일 (HTML, CSS, JavaScript, 이미지)','폴더에서 꺼내 직접 응답한다'],
['데이터 요청 (예: `/api/`로 시작하는 주소)','뒤쪽의 API 서버로 넘긴다']])
b+=HR()
b+=H1('6. 개발 서버를 그대로 쓰지 않는 이유')
b+=P('Python 서버로도 파일은 내줄 수 있었습니다.','그런데 왜 Nginx 같은 프로그램을','따로 쓸까요.')
b+=IMG(13,'월_13_Python문서_경고.png','Python 문서 http.server 맨 위의 경고 상자: "http.server is not recommended for production. It only implements basic security checks."',S_PY)
b+=P('Python 문서 맨 위의 경고입니다.','"**http.server는 운영 환경에 권장하지 않는다.','기본적인 보안 검사만 구현한다.**"')
b+=IMG(14,'월_14_Vite문서_preview_용도.png','Vite 문서 "정적 웹 페이지로 배포하기": package.json의 scripts에 build는 vite build, preview는 vite preview. "한 가지 유의할 점은, vite preview 명령은 로컬에서 어떤 형태로 빌드가 되는지 미리 확인하기 위한 용도일 뿐이며, 실제 배포용 서버를 의미하지는 않습니다."',S_VT)
b+=P('Vite 문서에도 비슷한 문장이 있습니다.','"**vite preview 명령은 로컬에서','어떤 형태로 빌드가 되는지','미리 확인하기 위한 용도일 뿐이며,','실제 배포용 서버를 의미하지는 않습니다.**"')
b+=TABLE(['프로그램','공식 문서에 적힌 용도'],[
['Python `http.server`','운영 환경에 권장하지 않는다. 기본적인 보안 검사만 구현한다'],
['`vite preview`','빌드 결과를 로컬에서 미리 확인하는 용도. 실제 배포용 서버가 아니다'],
['nginx','HTTP 웹 서버, 리버스 프록시, 콘텐츠 캐시, 로드 밸런서. 기능 목록에 SSL과 TLS, HTTP/2, HTTP/3, 로드 밸런싱이 있다']])
b+=P('개발할 때 켜는 서버와','여러 사람의 요청을 받는 서버는','만든 목적이 다릅니다.','웹 서버를 따로 두는 두 번째 이유입니다.')
b+=P('Vite 문서는 빌드 결과물인 `dist` 폴더를','원하는 플랫폼에 그대로 배포하면 된다고','적습니다.')
b+=P('5-1의 설정처럼 폴더를 내주는 웹 서버가','그 자리에 들어갈 수 있습니다.','(이 문장은 제 추론입니다.)')
b+=HR()
b+=H1('7. 정리')
b+=IMG(15,'월_15_정리카드.png','정리 카드: 서버는 응답하는 프로그램이다(MDN), localhost에도 HTTP가 있다(python -m http.server와 curl -i로 확인), file://은 서버를 거치지 않는다(Chromium 158에서 확인), Nginx는 널리 쓰이는 웹 서버다(파일을 내주는 일과 요청을 뒤쪽 서버로 넘기는 일). 개발용 서버는 개발할 때만')
b+=TABLE(['제 질문에 깔려 있던 전제','확인한 것'],[
['서버는 내 PC와 다른 가상의 공간이다','서버는 요청에 응답하는 프로그램이다. 그 프로그램이 도는 컴퓨터도 서버라고 부른다'],
['localhost에는 HTTP가 없다','localhost에서도 HTTP 요청과 응답이 오간다. HTTP가 없는 것은 파일을 직접 여는 `file://`이다'],
['localhost와 웹 서버는 비교 대상이다','localhost는 서버가 어디 있는지, 웹 서버는 어떤 프로그램인지에 대한 말이다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','공식 문서로 확인: 웹 서버의 두 가지 뜻(MDN), localhost와 loopback(RFC 6761, RFC 1122), nginx의 소개 문장과 예제 설정(nginx.org), http.server와 vite preview의 용도(Python 문서, Vite 문서)','직접 실행해 확인: Python 서버를 켜고 껐을 때의 응답, 파일로 열 때와 서버로 열 때의 차이(Chromium 158), 기다리는 주소에 따른 차이','확인하지 못함: Nginx를 실제로 설치해 돌려 보는 것, Windows에서의 명령 실행, 다른 PC에서의 접속, Chromium 외의 브라우저','제 추론: 5-2 마지막 표의 구성(화면 파일과 데이터 요청 나누기), 6번 마지막 문단')
b+=HR()
b+=H1('알게 된 것')
b+=P('**서버는 어딘가에 있는 공간이 아니었습니다.**','요청을 기다리는 프로그램이었고,','끄면 같은 주소라도 응답이 없었습니다.')
b+=P('**localhost는 HTTP가 없는 곳이 아니었습니다.**','그 프로그램이 내 PC 안에 있는 경우였습니다.')
b+=P('**Nginx는 처음 듣는 이름이었지만,**','하는 일의 뼈대는 Python 서버로 본 것과 같았습니다.','파일을 내주고, 요청을 넘깁니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[MDN - 웹 서버란 무엇일까?|https://developer.mozilla.org/ko/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_web_server]]')
b+=P('[[MDN 용어 사전 - 포트 (Port)|https://developer.mozilla.org/ko/docs/Glossary/Port]]')
b+=P('[[nginx.org - nginx 소개|https://nginx.org/en/]]')
b+=P("[[nginx.org - Beginner's Guide|https://nginx.org/en/docs/beginners_guide.html]]")
b+=P('[[Python 공식 문서 - http.server|https://docs.python.org/ko/3/library/http.server.html]]')
b+=P('[[Vite 공식 문서 - 정적 웹 페이지로 배포하기|https://ko.vite.dev/guide/static-deploy]]')
b+=P('[[IETF RFC 6761 - Special-Use Domain Names (6.3 localhost)|https://www.rfc-editor.org/rfc/rfc6761.html]]')
b+=P('[[IETF RFC 1122 - Requirements for Internet Hosts|https://www.rfc-editor.org/rfc/rfc1122.html]]')
b+=P('[[WHATWG Fetch Standard - scheme fetch|https://fetch.spec.whatwg.org/#scheme-fetch]]')
b+=P('[[Microsoft Learn - netstat|https://learn.microsoft.com/ko-kr/windows-server/administration/windows-commands/netstat]]')
b+=P('[[Microsoft Learn - Invoke-WebRequest (PowerShell 5.1)|https://learn.microsoft.com/ko-kr/powershell/module/microsoft.powershell.utility/invoke-webrequest?view=powershell-5.1]]')
b+=P('#Nginx #엔진엑스 #웹서버 #localhost #로컬호스트 #리버스프록시 #HTTP #웹개발입문 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/mon/2026-12-07_월_Nginx란_웹서버와_localhost.html'))
print('ok')
