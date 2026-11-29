from lib import *
# 대표 예시: 폴더 reading-notes, 파일 index.html(독서 노트 페이지), 포트 5500, 주소 http://127.0.0.1:5500/index.html
T='[AI활용] VS Code Live Server 설치 방법: HTML을 저장하면 브라우저가 바로 바뀌는 실시간 미리보기'
S_MK='출처: Visual Studio Marketplace의 Live Server 페이지(marketplace.visualstudio.com), 2026-11-29 캡처'
S_VS='출처: VS Code 공식 문서 "Extension Marketplace"(code.visualstudio.com/docs/configure/extensions/extension-marketplace), 2026-11-29 캡처'
S_RC='확장의 소스 코드에 있는 문구(Go Live, Port : 5500, Server is Started at port : 5500)를 바탕으로 다시 그린 화면 (재구성, 실제 캡처 아님)'
S_RD='예제 index.html을 샌드박스의 Chromium으로 실제 렌더링한 화면에 탭과 주소 표시줄을 그려 넣었습니다 (주소 표시줄은 재구성)'
S_MDN='출처: MDN Web Docs "How do you set up a local testing server?"(developer.mozilla.org), 2026-11-29 캡처'
S_LP='출처: Visual Studio Marketplace의 Live Preview 페이지(marketplace.visualstudio.com), 2026-11-29 캡처'
b=''
b+=IMG(1,'월_01_썸네일.png','대표 이미지(썸네일)')
b+=P('AI에게 웹 페이지를 만들어 달라고 하면','HTML 파일이 하나 생깁니다.','번거로운 것은 그다음입니다.')
b+=P('고치고, 저장하고,','브라우저로 넘어가 새로고침을 누르고,','다시 돌아와서 또 고칩니다.')
b+=P('8월에 이 반복을 줄여 주는 VS Code 확장을','깔아서 써 본 적이 있습니다.','그때 남긴 메모는 한 줄이었습니다.')
b+=Q('실제로 live server 익스텐션 깔아서 사용해보니 유용함')
b+=P('유용하다고만 적었고,','왜 저장만 해도 화면이 바뀌는지,','파일을 그냥 여는 것과 무엇이 다른지는 적어 두지 않았습니다.')
b+=P('이번에 공식 페이지와 확장의 소스 코드를 읽으면서','설치부터 원리까지 다시 정리했습니다.')
b+=P('결론부터 적으면,','**==Live Server는 내 PC에 작은 웹 서버를 띄우고, 파일을 저장할 때마다 브라우저를 대신 새로고침해 주는 VS Code 확장입니다. 설치한 뒤 폴더를 열고 오른쪽 아래의 Go Live만 누르면 됩니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-11-29','대상: Live Server 5.7.10 (게시자 Ritwick Dey, Marketplace 기준 마지막 업데이트 2026-02-27). 확장이 요구하는 VS Code는 1.51 이상','운영체제: Windows 기준으로 단축키를 적었습니다','근거: Visual Studio Marketplace 페이지, VS Code 공식 문서, 확장의 GitHub 저장소(README·설정 문서·소스 코드), MDN','제 기록은 "깔아서 써 보니 유용했다"는 한 줄뿐입니다. 그래서 단계별 화면은 제 PC를 찍은 것이 아니라 공식 페이지 캡처이고, 상태 표시줄 화면 한 장은 소스 코드의 문구로 다시 그린 것입니다')
b+=HR()
b+=H1('1. Live Server가 하는 일')
b+=IMG(2,'월_02_도식_새로고침_흐름.png','파일을 그냥 열었을 때와 Live Server를 켰을 때 비교: 그냥 열면 코드 수정 → 저장 → 브라우저로 이동 → F5 → 확인을 고칠 때마다 반복하고, Live Server를 켜면 코드 수정 → 저장 → 브라우저가 스스로 새로고침 → 확인으로 줄어든다')
b+=P('하는 일은 두 가지입니다.')
b+=P('**첫째, 내 PC 안에 작은 웹 서버를 띄웁니다.**','브라우저는 파일을 직접 여는 대신','이 서버에 페이지를 달라고 요청합니다.')
b+=P('**둘째, 폴더의 파일이 바뀌는지 지켜봅니다.**','바뀌면 열려 있는 브라우저에','다시 읽으라고 알려 줍니다.')
b+=P('그래서 저는 저장만 하면 됩니다.','새로고침은 Live Server가 대신 누르는 셈입니다.')
b+=IMG(3,'월_03_Marketplace_LiveServer.png','Visual Studio Marketplace의 Live Server 페이지: 이름 Live Server, 게시자 Ritwick Dey, 84,879,264 installs, 별점 옆 (520), Free, 설명 "Launch a development local Server with live reload feature for static & dynamic pages", Install 버튼',S_MK)
b+=P('Marketplace의 소개 문구는 이렇습니다.','"**정적·동적 페이지를 위한, 라이브 리로드 기능이 있는 로컬 개발 서버를 실행한다.**"')
b+=P('설치 수는 2026-11-29 기준 **84,879,264**입니다.','VS Code 확장 중에서도 많이 쓰이는 편입니다.')
b+=HR()
b+=H1('2. 준비물과 환경')
b+=TABLE(['항목','내용'],[
['VS Code','설치돼 있어야 한다. 확장이 요구하는 버전은 1.51 이상'],
['인터넷','확장을 내려받을 때 필요하다'],
['폴더','HTML 파일이 들어 있는 폴더 하나. 이 글에서는 `reading-notes`'],
['HTML 파일','이 글에서는 `index.html`. 독서 노트 페이지다'],
['브라우저','따로 설정하지 않으면 PC의 기본 브라우저가 열린다']])
b+=P('예제로 쓸 `index.html`은 이렇게 생겼습니다.')
b+=CODE('''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <title>독서 노트</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>이번 달 읽은 책</h1>
  <ul>
    <li>달리기를 다룬 에세이</li>
    <li>파이썬 입문서</li>
  </ul>
</body>
</html>''',[('<head>','#ffd43b'),('</head>','#ffd43b'),('<body>','#8ce99a'),('</body>','#8ce99a')])
b+=BOX('**줄 단위로 보면**','`<!DOCTYPE html>`: 이 문서가 HTML이라는 선언','`<head>` ~ `</head>`: 화면에 직접 보이지 않는 정보. 글자 인코딩, 탭에 뜨는 제목, 불러올 CSS 파일','`<link rel="stylesheet" href="style.css">`: 같은 폴더의 `style.css`를 불러온다','`<body>` ~ `</body>`: 화면에 보이는 내용. 제목 하나와 목록 두 줄','`</body>`는 뒤에서 한 번 더 나옵니다. Live Server가 이 자리를 씁니다')
b+=HR()
b+=H1('3. 설치하기')
b+=H2('3-1. 확장 보기 열기')
b+=IMG(4,'월_04_VSCode문서_확장보기.png','VS Code 공식 문서의 Browse for extensions: 왼쪽 Activity Bar의 Extensions 아이콘을 누르거나 View: Extensions 명령(Ctrl+Shift+X)으로 Extensions view를 연다. 아래 그림은 인기 확장 목록과 확장 상세 화면',S_VS)
b+=P('VS Code 왼쪽 세로 줄(Activity Bar)에서','네모 네 개 모양 아이콘을 누릅니다.','단축키는 **Ctrl+Shift+X**입니다.')
b+=P('공식 문서는 이렇게 설명합니다.','"**VS Code 안에서 확장을 둘러보고 설치할 수 있다.**"','목록의 각 항목에는','설명, 게시자, 내려받은 수, 별점이 함께 보입니다.')
b+=H2('3-2. Live Server를 검색하고 게시자 확인하기')
b+=P('검색창에 `Live Server`를 입력합니다.','이름이 비슷한 확장이 여러 개 나옵니다.','**이름만 보지 말고 게시자를 확인합니다.**')
b+=TABLE(['확인할 것','값'],[
['이름','Live Server'],
['게시자','Ritwick Dey'],
['식별자(Unique Identifier)','`ritwickdey.LiveServer`'],
['설치 수','84,879,264 (2026-11-29 기준)'],
['버전','5.7.10']])
b+=P('검색창에 `@id:ritwickdey.LiveServer`처럼','식별자로 찾는 방법도 공식 문서에 나와 있습니다.','식별자는 겹치지 않으니 가장 확실합니다.')
b+=H2('3-3. Install 누르기')
b+=IMG(5,'월_05_VSCode문서_설치와_게시자확인.png','VS Code 공식 문서의 Install an extension: Install 버튼을 누르면 설치되고, 끝나면 버튼이 Manage 톱니바퀴로 바뀐다. Important 상자: 확장은 VS Code와 같은 권한을 가지며, 1.97부터는 제3자 게시자의 확장을 처음 설치할 때 게시자를 신뢰하는지 묻는 창이 뜬다',S_VS)
b+=P('**Install** 버튼을 누릅니다.','설치가 끝나면 버튼이 톱니바퀴(Manage)로 바뀝니다.')
b+=P('중간에 창이 하나 뜰 수 있습니다.','공식 문서의 Important 상자에 적힌 내용입니다.','"**확장은 VS Code와 같은 권한을 가진다. 1.97 버전부터, 제3자 게시자의 확장을 처음 설치할 때 그 게시자를 신뢰하는지 확인하는 창이 뜬다.**"')
b+=P('3-2에서 게시자를 확인한 이유가 이것입니다.','확장은 내 PC에서 VS Code와 같은 권한으로 돌아갑니다.')
b+=BOX('**다른 설치 방법 (확장의 README)**','`Ctrl+P`를 누르고 아래를 입력한다','`ext install ritwickdey.liveserver`')
b+=HR()
b+=H1('4. 실행하기')
b+=H2('4-1. 폴더 열기')
b+=P('**파일 하나가 아니라 폴더를 엽니다.**','File > Open Folder에서','`reading-notes` 폴더를 고릅니다.')
b+=P('폴더 없이 실행하면','확장이 이런 오류 메시지를 띄우게 되어 있습니다.','(소스 코드에서 확인한 문구입니다)')
b+=CODE('''Open a folder or workspace... (File -> Open Folder)''')
b+=P('서버가 어느 폴더를 내보낼지 알아야 하기 때문입니다.','연 폴더가 서버의 뿌리(root)가 됩니다.')
b+=H2('4-2. Go Live 누르기')
b+=IMG(6,'월_06_Marketplace_실행방법.png','Marketplace 페이지의 Shortcuts to Start/Stop Server: 1. 상태 표시줄의 Go Live를 눌러 서버를 켜고 끈다(화살표가 Go Live를 가리키는 그림) 2. 탐색기에서 HTML 파일을 우클릭해 Open with Live Server. 오른쪽 More Info에는 Version 5.7.10, Released on 2017. 6. 28., Last updated 2026. 2. 27., Publisher Ritwick Dey, Unique Identifier ritwickdey.LiveServer',S_MK)
b+=P('`index.html`을 연 상태에서','VS Code 창 **오른쪽 아래**를 봅니다.','`Go Live`라는 글자가 있습니다. 누릅니다.')
b+=IMG(7,'월_07_상태표시줄_전후.png','상태 표시줄 전후: 켜기 전에는 오른쪽 끝에 Go Live, 켠 뒤에는 Port : 5500으로 바뀌고 "Server is Started at port : 5500" 알림이 뜬다',S_RC)
b+=P('세 가지가 일어납니다.','알림이 뜹니다.','`Server is Started at port : 5500`','상태 표시줄의 글자가 `Port : 5500`으로 바뀝니다.','기본 브라우저가 열리면서 페이지가 보입니다.')
b+=P('README에는 시작하는 방법이 다섯 가지 적혀 있습니다.')
b+=TABLE(['방법','어떻게'],[
['1. 상태 표시줄','오른쪽 아래 `Go Live` 클릭'],
['2. 탐색기','HTML 파일 우클릭 → `Open with Live Server`'],
['3. 편집기','열어 둔 HTML 위에서 우클릭 → `Open with Live Server`'],
['4. 단축키','`Alt+L`, `Alt+O` (두 번 연달아 누른다)'],
['5. 명령 팔레트','`F1` 또는 `Ctrl+Shift+P` → `Live Server: Open With Live Server`']])
b+=BOX('**README의 주의 문구**','작업 폴더에 `.html`이나 `.htm` 파일이 하나도 없으면 4번과 5번 방법으로 시작해야 한다')
b+=H2('4-3. 끄기')
b+=P('상태 표시줄의 `Port : 5500`을 다시 누릅니다.','단축키는 `Alt+L`, `Alt+C`입니다.','꺼지면 `Server is now offline.` 알림이 뜹니다.')
b+=HR()
b+=H1('5. 잘 됐는지 확인하기')
b+=IMG(8,'월_08_저장전후_브라우저.png','저장 전과 후: 주소 127.0.0.1:5500/index.html의 독서 노트 페이지. 저장 전에는 제목 "이번 달 읽은 책"과 목록 두 줄, 제목을 "11월에 읽은 책 3권"으로 고치고 "여행 산문집" 한 줄을 추가해 저장한 뒤에는 화면이 그대로 바뀌어 있다',S_RD)
b+=P('확인할 것은 두 가지입니다.')
b+=P('**첫째, 주소입니다.**','브라우저 주소창이 이렇게 시작해야 합니다.')
b+=CODE('''http://127.0.0.1:5500/index.html''')
b+=TABLE(['조각','뜻'],[
['`http://`','파일을 직접 연 것이 아니라 서버에 요청했다'],
['`127.0.0.1`','내 PC 자신을 가리키는 주소'],
['`5500`','포트 번호. Live Server의 기본값'],
['`/index.html`','연 폴더(root) 기준의 파일 경로']])
b+=P('**둘째, 저장했을 때의 반응입니다.**','VS Code에서 제목을 고치고 목록에 한 줄을 추가한 뒤','**Ctrl+S**를 누릅니다.','브라우저 쪽은 건드리지 않습니다.')
b+=P('화면이 바뀌어 있으면 된 것입니다.')
b+=BOX('**저장을 해야 바뀝니다**','VS Code 공식 문서: "기본적으로 VS Code는 변경 내용을 디스크에 저장하려면 명시적인 동작(Ctrl+S)이 필요하다"','저장까지 자동으로 하고 싶으면 File > Auto Save를 켠다. 설정 이름은 `files.autoSave`이고, `afterDelay`로 두면 기본 1000ms 뒤에 저장된다')
b+=HR()
b+=H1('6. 저장하면 왜 화면이 바뀔까')
b+=IMG(9,'월_09_도식_동작원리.png','동작 원리: 1 VS Code에서 저장 → 2 Live Server가 변경을 감지 → 3 WebSocket으로 브라우저에 reload 신호 → 4 브라우저가 새로고침. 서버는 index.html을 보낼 때 </body> 앞에 "Code injected by live-server" 스크립트를 끼워 넣는다. CSS 파일만 바뀌면 refreshcss, 끼워 넣을 자리(</body>, </head>, </svg>)가 없으면 자동 새로고침이 되지 않는다')
b+=P('8월에는 여기까지 궁금해하지 않았습니다.','이번에 확장의 소스 코드를 열어 봤습니다.')
b+=P('**브라우저가 받는 HTML은 제가 쓴 파일과 조금 다릅니다.**','서버가 파일을 보내면서','`</body>` 바로 앞에 스크립트를 하나 끼워 넣습니다.')
b+=CODE('''<!-- Code injected by live-server -->
<script>
  var socket = new WebSocket(address);
  socket.onmessage = function (msg) {
    if (msg.data == 'reload') window.location.reload();
    else if (msg.data == 'refreshcss') refreshCSS();
  };
</script>''',[("'reload'",'#ffd43b'),("'refreshcss'",'#ffd43b'),('WebSocket','#8ce99a')])
b+=BOX('**줄 단위로 보면** (저장소의 lib/live-server/injected.html에서 핵심만 옮겼습니다)','`new WebSocket(address)`: 브라우저가 서버와 연결을 하나 열어 둔다. 요청하고 끝나는 것이 아니라 계속 이어져 있는 통로다','`socket.onmessage`: 서버가 그 통로로 무언가 보내면 실행될 함수','`reload`가 오면 `window.location.reload()`: 페이지 전체를 다시 읽는다. F5와 같은 일이다','`refreshcss`가 오면 `refreshCSS()`: 스타일시트만 새로 받는다')
b+=P('서버 쪽에서는 폴더의 파일을 지켜보다가','바뀐 파일이 `.css`면 `refreshcss`를,','그 밖이면 `reload`를 보냅니다.')
b+=P('**정리하면, 새로고침을 누르는 손이 스크립트로 바뀐 것입니다.**','누르라는 신호는 서버가 보냅니다.')
b+=P('이 구조를 알고 나니 주의 사항 두 가지가 이해됐습니다.')
b+=TABLE(['주의 사항','이유'],[
['`<body>`나 `<head>`가 없는 파일은 자동 새로고침이 안 된다','스크립트를 `</body>`, `</head>`, `</svg>` 중 하나의 앞에 끼워 넣는데, 그 자리가 없다. 이때 뜨는 경고 문구는 `Live Reload is not possible without a head or body tag.`'],
['저장하지 않으면 바뀌지 않는다','서버가 보는 것은 편집기 화면이 아니라 디스크의 파일이다']])
b+=HR()
b+=H1('7. 파일을 더블클릭해서 여는 것과 뭐가 다를까')
b+=IMG(10,'월_10_MDN_file_URL의_문제.png','MDN의 The problem with using file URLs: file:// URL로 직접 열면 실행되지 않는 예제가 있다. 이유 세 가지 — 비동기 요청을 쓰는 경우(Chrome 등은 로컬 파일에서 async 요청을 실행하지 않는다), 서버 쪽 언어를 쓰는 경우, 다른 파일을 포함하는 경우(file:// 요청을 cross-origin으로 취급해 CORS 오류가 날 수 있다)',S_MDN)
b+=P('`index.html`을 탐색기에서 더블클릭해도','브라우저에 열립니다.','그런데 주소가 다릅니다.')
b+=TABLE(['여는 방법','주소의 시작','브라우저가 하는 일'],[
['파일 더블클릭','`file://`','내 디스크의 파일을 직접 읽는다'],
['Live Server','`http://127.0.0.1:5500`','내 PC의 서버에 요청해서 받는다']])
b+=P('MDN은 `file://`로 열면 돌아가지 않는 경우를','세 가지로 듭니다.','JavaScript로 데이터를 요청하는 페이지.','서버 쪽 언어가 필요한 페이지.','다른 파일을 불러오는 페이지.')
b+=P('세 번째는 이렇게 적혀 있습니다.','"**브라우저는 보통 file:// 로 자원을 불러오는 요청을 cross-origin 요청으로 다룬다. 그래서 다른 로컬 파일을 포함하는 로컬 파일을 열면 CORS 오류가 날 수 있다.**"')
b+=P('글자와 CSS만 있는 페이지는 더블클릭으로도 보입니다.','하지만 AI가 만들어 준 페이지가','JavaScript로 다른 파일을 읽어 오기 시작하면','`file://`에서는 막힐 수 있습니다.','**그때는 서버로 열어야 합니다.**')
b+=HR()
b+=H1('8. 자주 만나는 상황')
b+=BOX('제가 겪은 일이 아니라, 공식 문서와 소스 코드에서 찾은 내용입니다')
b+=TABLE(['상황','확인할 것'],[
['`Go Live`가 보이지 않는다','폴더를 열었는지 본다. 폴더에 `.html` 파일이 없으면 단축키(`Alt+L`, `Alt+O`)나 명령 팔레트로 시작한다'],
['포트가 5500이 아니다','5500을 다른 프로그램이 쓰고 있으면 다음 번호로 넘어간다. 알림 문구: `The default port : 5500 is currently taken, changing port to : 5501.`'],
['저장해도 화면이 그대로다','파일에 `<body>`나 `<head>`가 있는지, 실제로 저장했는지 본다'],
['`.scss`나 `.ts`를 고쳤는데 반응이 없다','기본 설정에서 변경 감지 대상이 아니다 (`liveServer.settings.ignoreFiles`)'],
['휴대폰에서도 보고 싶다','FAQ: PC와 휴대폰을 같은 네트워크에 연결하고, PC의 IPv4 주소와 포트 번호로 접속한다']])
b+=P('설정을 바꾸고 싶으면','프로젝트 폴더에 `.vscode/settings.json`을','만들어 적습니다.','확장의 FAQ에 나오는 방법입니다.')
b+=CODE('''{
  "liveServer.settings.port": 4500,
  "liveServer.settings.NoBrowser": false
}''',[('"liveServer.settings.port"','#8ce99a'),('"liveServer.settings.NoBrowser"','#8ce99a')])
b+=TABLE(['설정','기본값','뜻'],[
['`liveServer.settings.port`','5500','포트 번호. 0이면 무작위'],
['`liveServer.settings.host`','127.0.0.1','주소에 쓸 호스트 이름'],
['`liveServer.settings.root`','/','서버의 뿌리. 작업 폴더 안의 하위 폴더로 바꿀 수 있다'],
['`liveServer.settings.NoBrowser`','false','true면 브라우저를 자동으로 열지 않는다'],
['`liveServer.settings.wait`','100','변경을 감지한 뒤 새로고침까지 기다리는 시간(ms)'],
['`liveServer.settings.fullReload`','false','true면 CSS만 바뀌어도 페이지 전체를 다시 읽는다']])
b+=HR()
b+=H1('9. 비슷한 확장: Live Preview')
b+=IMG(11,'월_11_Marketplace_LivePreview.png','Visual Studio Marketplace의 Live Preview 페이지: 게시자 Microsoft(인증 표시), 14,167,908 installs, Preview 배지, 설명 "Hosts a local server in your workspace for you to preview your webpages on.", 본문에 "This is the pre-release edition of Live Preview for early feedback and testing", "WARNING: This extension is still under development!", More Info의 Version 0.5.2026092301, Last updated 2026. 9. 23.',S_LP)
b+=P('검색 결과에 **Live Preview**라는 확장도 같이 나옵니다.','게시자가 Microsoft입니다.','7번에서 본 MDN 문서가 예로 드는 것도 이쪽입니다.')
b+=TABLE(['','Live Server','Live Preview'],[
['게시자','Ritwick Dey','Microsoft'],
['설치 수 (2026-11-29)','84,879,264','14,167,908'],
['상태','버전 5.7.10','Preview 배지. "아직 개발 중"이라는 경고 문구가 있다'],
['화면이 뜨는 곳','PC의 기본 브라우저','VS Code 안의 옆 패널 (바깥 브라우저도 지원)'],
['기본 주소','`http://127.0.0.1:5500`','`http://127.0.0.1:3000` (MDN의 설명)']])
b+=BOX('**기준**','제가 써 본 것은 Live Server뿐입니다. Live Preview 쪽은 사용 후기가 아니라 Marketplace 페이지와 MDN 문서의 내용입니다','어느 쪽이 더 좋다는 결론은 내리지 않았습니다. 이름이 비슷해서 헷갈리지 않도록 나란히 적어 둔 것입니다')
b+=P('Live Preview 페이지는','어떤 프로젝트에 맞는지도 적어 두었습니다.','"**서버가 아직 만들어져 있지 않은 프로젝트에 가장 쓸모 있다 (React, Angular 등을 쓰는 앱이 아닌 경우).**"')
b+=P('React나 Next.js 프로젝트에는','이미 자체 개발 서버가 있습니다.','`npm run dev`가 그 역할입니다.')
b+=HR()
b+=H1('10. 정리')
b+=IMG(12,'월_12_정리카드.png','정리 카드: 게시자를 확인하고 설치한다(Ritwick Dey, ritwickdey.LiveServer), 폴더를 열고 Go Live를 누른다(Alt+L, Alt+O), 저장해야 바뀐다(Ctrl+S, Auto Save), 주소가 http://로 시작한다(file://와 http://127.0.0.1:5500)')
b+=TABLE(['8월에 적어 둔 것','이번에 확인한 것'],[
['깔아서 써 보니 유용하다','하는 일은 두 가지다. 내 PC에 웹 서버를 띄우고, 파일이 바뀌면 브라우저에 알린다'],
['(적지 않음) 왜 저장만 해도 바뀌는가','서버가 HTML에 스크립트를 끼워 넣고 WebSocket으로 reload 신호를 보낸다'],
['(적지 않음) 그냥 여는 것과 차이','주소가 `file://`이 아니라 `http://`다. 다른 파일을 불러오는 페이지는 서버로 열어야 한다'],
['(적지 않음) 어느 확장인가','이름이 비슷한 확장이 많다. 게시자 Ritwick Dey, 식별자 `ritwickdey.LiveServer`']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인됨(공식 페이지·문서): 설치 수, 버전, 게시자, 시작 방법 다섯 가지, 단축키, 설정의 기본값, 게시자 신뢰 확인 창(VS Code 1.97부터), file:// 주소의 문제 세 가지','확인됨(확장의 소스 코드): 상태 표시줄 문구, 알림 문구, 끼워 넣는 스크립트의 내용, reload와 refreshcss의 구분','확인하지 못함: 이번에 제 PC에서 다시 설치해 화면을 찍지는 않았습니다. 최신 VS Code에서 버튼 위치나 창 모양이 조금 다를 수 있습니다','확인하지 못함: Live Preview는 써 보지 않았습니다')
b+=HR()
b+=H1('알게 된 것')
b+=P('**"유용하다" 한 줄 뒤에 구조가 있었습니다.**','웹 서버 하나, 파일을 지켜보는 눈 하나,','그리고 브라우저 안에 끼워 넣은 스크립트 하나입니다.')
b+=P('**설치 글에서 제일 중요한 한 줄은 게시자 확인이었습니다.**','확장은 VS Code와 같은 권한으로 돌아가고,','이름이 비슷한 확장은 생각보다 많았습니다.')
b+=P('**그리고 주소창을 보는 습관이 하나 생겼습니다.**','`file://`인지 `http://`인지에 따라','같은 HTML이 다르게 동작할 수 있습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Visual Studio Marketplace - Live Server|https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer]]')
b+=P('[[GitHub - ritwickdey/vscode-live-server (README, docs/settings.md, docs/faqs.md, 소스 코드)|https://github.com/ritwickdey/vscode-live-server]]')
b+=P('[[VS Code 공식 문서 - Extension Marketplace|https://code.visualstudio.com/docs/configure/extensions/extension-marketplace]]')
b+=P('[[VS Code 공식 문서 - Basic editing (Save / Auto Save)|https://code.visualstudio.com/docs/editing/codebasics]]')
b+=P('[[MDN - How do you set up a local testing server?|https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/set_up_a_local_testing_server]]')
b+=P('[[Visual Studio Marketplace - Live Preview|https://marketplace.visualstudio.com/items?itemName=ms-vscode.live-server]]')
b+=P('#VSCode #LiveServer #라이브서버 #GoLive #VSCode확장 #HTML미리보기 #LivePreview #웹개발입문 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/mon/2026-11-30_월_VSCode_Live_Server_설치.html'))
print('ok')
