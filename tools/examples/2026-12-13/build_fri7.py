from lib import *
# 대표 예시: 독서 노트를 다루는 가상의 MCP 서버 reading-notes 와 그 도구 search_notes, add_note, list_books. 설명하려고 지어낸 이름이며 실제 서버가 아니다
T='[AI활용] Claude Code MCP Tool Search란? 도구 정의를 미뤄 두는 방식과 ENABLE_TOOL_SEARCH 설정'
S_MCP='출처: Claude Code 문서 "Connect Claude Code to tools via MCP"(code.claude.com/docs/en/mcp), 2026-12-13 캡처'
S_GLO='출처: Claude Code 문서 "Glossary"(code.claude.com/docs/en/glossary), 2026-12-13 캡처'
S_COST='출처: Claude Code 문서 "Manage costs effectively"(code.claude.com/docs/en/costs), 2026-12-13 캡처'
S_CHG='출처: Claude Code 문서 "Claude Code changelog"(code.claude.com/docs/en/changelog), 2026-12-13 캡처'
b=''
b+=IMG(1,'금_01_썸네일.png','대표 이미지(썸네일)')
b+=P('Claude Code를 공부하면서','적어 둔 메모가 있습니다.')
b+=BOX('**메모에 적혀 있던 내용** (2026-08)','MCP 도구는 대화를 시작하기도 전에 컨텍스트 윈도우를 차지한다.')
b+=P('한 달쯤 뒤에 공식 문서를 읽었는데','설명이 달랐습니다.','도구 정의는 기본으로 미뤄진다는 것이었습니다.')
b+=P('그때 노트에는','"더 최근인 공식 문서를 따른다"고','적어 두었습니다.')
b+=P('석 달 가까이 지난 지금의 문서를','처음부터 다시 읽었습니다.','기본값이 바뀌어 온 기록도 찾아봤습니다.')
b+=P('결론부터 적으면,','**==지금의 Claude Code는 MCP 도구의 정의를 기본으로 미뤄 둡니다. 세션을 시작할 때 컨텍스트에 들어가는 것은 도구 이름과 서버 안내뿐이고, 도구의 전체 정의는 Claude가 그 도구를 쓰려고 할 때 검색해서 가져옵니다. 이 방식이 MCP Tool Search이고, 따로 켤 필요가 없습니다. 다만 이름과 안내는 여전히 들어가므로 차지하는 양이 0이 되지는 않습니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-13','대상: Claude Code 공식 문서. 확인한 날 changelog의 맨 위 버전은 2.1.346(2026-12-11)이었습니다','근거: Claude Code 문서의 "Connect Claude Code to tools via MCP", "Glossary", "Manage costs effectively", "How Claude Code works", "Explore the context window", "Tools reference", "Environment variables", "Claude Code changelog", Agent SDK 문서의 "Scale to many tools with tool search", MCP 명세의 "Tools"','제 기록: 2026-08 메모의 한 줄과, 2026-09에 기준을 바꾼 기록입니다. 노트에는 "검토 필요" 표시가 붙어 있습니다','실행 여부: **이 글은 직접 실행한 결과가 아니라 공식 문서를 읽고 정리한 것입니다.** `/context` 화면을 찍거나 토큰 수를 재 보지 않았습니다','그림: 도식은 문서의 설명을 제가 그림으로 옮긴 것이고, 막대의 길이 같은 것은 임의로 그렸습니다','예제 이름: 독서 노트를 다루는 가상의 MCP 서버와 도구 `search_notes`를 예로 듭니다. 실제 서버가 아닙니다')
b+=HR()
b+=H1('1. 도구의 "이름"과 "정의"는 크기가 다르다')
b+=IMG(2,'금_02_도식_이름은_먼저_정의는_나중에.png','같은 도구, 두 가지 크기. 세션을 시작할 때 들어가는 것: 도구 이름(search_notes, add_note, list_books)과 서버 안내. Claude는 어떤 도구가 있는지만 안다. 도구를 쓰려 할 때 들어오는 것: 도구 정의 전체, 곧 name, description, inputSchema. Claude가 어떻게 부르는지까지 안다. MCP Tool Search는 뒤쪽을 필요해질 때까지 미뤄 두는 기능이다. 도구 이름과 내용은 설명하려고 지어낸 예다')
b+=P('MCP 서버는 Claude Code에','도구를 건네줍니다.')
b+=P('MCP 명세를 보면','도구 정의에는 세 가지가 들어 있습니다.')
b+=TABLE(['항목','내용'],[
['`name`','도구의 이름'],
['`description`','무슨 일을 하는 도구인지 적은 설명'],
['`inputSchema`','어떤 입력을 받는지 적은 JSON Schema']])
b+=P('이름은 짧습니다.','설명과 스키마는 깁니다.','도구가 수십 개면 그 차이가 커집니다.')
b+=P('**MCP Tool Search는','긴 쪽을 나중으로 미루는 기능입니다.**')
b+=HR()
b+=H1('2. 공식 문서는 이렇게 설명한다')
b+=IMG(3,'금_03_ClaudeCode문서_Scale_with_MCP_tool_search.png','Claude Code 문서의 "Scale with MCP tool search" 절(영어). tool search는 Claude가 필요로 할 때까지 도구 정의를 미뤄서 MCP의 컨텍스트 사용량을 낮게 유지한다. 세션을 시작할 때는 도구 이름과 서버 안내만 로드되므로 MCP 서버를 더 추가해도 컨텍스트 윈도우에 미치는 영향이 작다. 서버당 도구 개수에 고정된 상한은 없고 실질적인 한계는 컨텍스트 예산이다. 아래 상자: Azure에 호스팅된 Microsoft Foundry 배포에서는 지원되지 않는다',S_MCP)
b+=P('Claude Code 문서의 설명입니다.','영어로 되어 있어 제가 옮겨 적습니다.')
b+=P('tool search는 Claude가 필요로 할 때까지','도구 정의를 미뤄 둡니다.')
b+=P('**세션을 시작할 때는','도구 이름과 서버 안내만 로드됩니다.**')
b+=P('그래서 MCP 서버를 더 붙여도','컨텍스트 윈도우에 미치는 영향이','작다고 합니다.')
b+=IMG(4,'금_04_ClaudeCode문서_용어집_MCP_Tool_Search.png','Claude Code 문서 용어집의 "MCP Tool Search" 항목(영어). 필요해질 때까지 MCP 도구 스키마를 미뤄 컨텍스트를 아끼는 방식이다. 시작할 때는 도구 이름과 서버 안내만 로드되고, Claude가 특정 도구를 쓰기로 하면 전체 스키마를 그때 가져온다. 쉬고 있는 MCP 서버가 컨텍스트를 많이 쓰지 않게 해 준다',S_GLO)
b+=P('용어집에도 같은 내용이 있습니다.','쉬고 있는 MCP 서버가','컨텍스트를 많이 쓰지 않게 해 준다는 것입니다.')
b+=P('서버 안내는 MCP 서버가','자기 도구를 언제 쓰면 되는지','알려 주는 글입니다.')
b+=P('문서는 서버 안내가','Claude가 도구를 검색할 때를','판단하는 데 쓰인다고 적습니다.')
b+=HR()
b+=H1('3. 미뤄 둔 정의는 어떻게 가져오나')
b+=IMG(5,'금_05_도식_Tool_Search의_흐름.png','MCP Tool Search의 흐름 다섯 단계. 1 세션 시작: 도구 이름과 서버 안내만 컨텍스트에 들어간다. 2 작업 중에 도구가 필요해진다. 3 Claude가 ToolSearch를 불러 미뤄 둔 도구 가운데 관련 있는 것을 검색한다. 4 찾은 도구의 전체 스키마가 이때 컨텍스트에 들어온다. 5 도구를 호출한다. 쓰지 않은 도구의 정의는 끝까지 들어오지 않는다. 문서의 설명을 그림으로 옮긴 것이고 직접 실행해 본 화면이 아니다')
b+=P('Claude Code에는','`ToolSearch`라는 도구가 들어 있습니다.')
b+=P('도구 목록 문서에는','미뤄 둔 도구를 검색해서 로드하는 도구라고','적혀 있습니다.')
b+=TABLE(['단계','일어나는 일','컨텍스트에 있는 것'],[
['1','세션을 시작한다','도구 이름, 서버 안내'],
['2','작업 중에 도구가 필요해진다','도구 이름, 서버 안내'],
['3','Claude가 `ToolSearch`로 관련 도구를 찾는다','도구 이름, 서버 안내'],
['4','찾은 도구의 정의가 로드된다','앞의 것 + 찾은 도구의 정의'],
['5','도구를 호출한다','앞의 것 + 호출 결과']])
b+=P('Agent SDK 문서에는','조금 더 자세한 설명이 있습니다.','같은 기능을 SDK 쪽에서 적은 문서입니다.')
b+=TABLE(['Agent SDK 문서에 적힌 내용','뜻'],[
['관련 있는 도구를 한 번에 다섯 개까지 로드한다','검색 한 번에 들어오는 양이 정해져 있다'],
['로드된 도구는 다음 턴에도 남아 있다','같은 도구를 매번 다시 찾지 않는다'],
['그 메시지가 압축되면 다시 검색한다','압축 뒤에는 정의가 빠질 수 있다'],
['검색할 때마다 왕복이 한 번 늘어난다','미루는 데에도 비용이 있다'],
['도구가 10개쯤보다 적으면 미리 올리는 편이 대체로 빠르다','도구가 적으면 이득이 작다']])
b+=P('이 숫자들은 Agent SDK 문서의 것입니다.','Claude Code의 MCP 문서에는','숫자가 나오지 않습니다.')
b+=HR()
b+=H1('4. 설정은 ENABLE_TOOL_SEARCH 하나다')
b+=IMG(6,'금_06_ClaudeCode문서_ENABLE_TOOL_SEARCH_표.png','Claude Code 문서의 ENABLE_TOOL_SEARCH 표(영어). (unset): 모든 MCP 도구를 미루고 필요할 때 로드한다. true: 미룬다. auto: 문턱값 방식으로, 정의의 합이 컨텍스트 윈도우의 10% 미만인 동안에는 미리 올리고 10% 이상이면 tool search가 켜진다. auto:N: 문턱값을 N%로 정한다. false: 모든 MCP 도구를 미리 올린다. 아래에 ENABLE_TOOL_SEARCH=auto:5 claude 와 ENABLE_TOOL_SEARCH=false claude 예시, settings.json의 env에 넣어도 된다는 문장이 있다',S_MCP)
b+=TABLE(['값','동작'],[
['설정하지 않음','MCP 도구를 모두 미루고 필요할 때 로드한다 (기본값)'],
['`true`','위와 같다'],
['`auto`','문턱값 방식. 정의의 합이 컨텍스트 윈도우의 10% 미만이면 미리 올리고, 10% 이상이면 tool search가 켜진다'],
['`auto:N`','문턱값을 N%로 바꾼다. `auto:5`는 5%다'],
['`false`','MCP 도구를 모두 미리 올린다']])
b+=IMG(7,'금_07_도식_값에_따라_올라가는_것.png','ENABLE_TOOL_SEARCH의 값에 따라 세션을 시작할 때 올라가는 것. 설정 안 함과 true(기본값): 도구 이름과 서버 안내만 올라가고 MCP 도구를 모두 미룬다. auto: 정의의 합이 컨텍스트의 10%보다 작으면 정의까지 미리 올린다. auto:N: 문턱값만 바꾼다. false: MCP 도구를 모두 미리 올린다. 막대의 길이는 뜻을 보이려고 임의로 그린 것이고 실제 비율을 잰 값이 아니다')
b+=P('**기본값이 이미 "모두 미룸"입니다.**','문서에도 기본으로 켜져 있다고','적혀 있습니다.')
b+=P('값을 바꾸고 싶으면','`settings.json`의 `env`에 넣습니다.')
b+=CODE('''{
  "env": {
    "ENABLE_TOOL_SEARCH": "auto:5"
  }
}''',[('"ENABLE_TOOL_SEARCH"','#ffd43b'),('"auto:5"','#8ce99a')])
b+=BOX('**줄 단위로 보면** (파일 `settings.json`)','2번째 줄 `"env": {`: Claude Code를 실행할 때마다 적용할 환경 변수를 적는 자리다','3번째 줄 `"ENABLE_TOOL_SEARCH": "auto:5"`: 도구 정의의 합이 컨텍스트의 5% 이상이 되면 tool search를 켜는 문턱값 방식으로 바꾼다. 값은 따옴표로 감싼 문자열로 적는다','파일 위치: 나에게만, 모든 프로젝트에 적용하려면 `~/.claude/settings.json`에 둔다고 문서에 적혀 있다')
b+=P('이 모양은 환경 변수 문서의 예시에서','변수 이름만 바꾼 것입니다.','직접 적용해 보지는 않았습니다.')
b+=P('한 번만 바꿔서 실행하는 방법도','환경 변수 문서에 나옵니다.','Windows PowerShell의 예는 이런 모양입니다.')
b+=CODE('''$env:ENABLE_TOOL_SEARCH = "false"
claude''',[('ENABLE_TOOL_SEARCH','#ffd43b')])
b+=BOX('**줄 단위로 보면** (Windows PowerShell)','1번째 줄: 지금 열려 있는 터미널에서만 `ENABLE_TOOL_SEARCH`를 `false`로 둔다','2번째 줄: 그 상태로 Claude Code를 실행한다','문서의 예시(`$env:API_TIMEOUT_MS = "1200000"`)에서 변수 이름과 값만 바꾼 것이다. 직접 실행해 보지는 않았다')
b+=HR()
b+=H1('5. 미뤄지지 않는 경우도 있다')
b+=P('기본값이 켜짐이어도','정의가 처음부터 올라가는 경우가','문서에 적혀 있습니다.')
b+=TABLE(['경우','동작'],[
['Opus 4, Sonnet 4보다 이전 모델','MCP 도구를 모두 미리 올린다. `true`로 두어도 바뀌지 않는다'],
['Azure에 호스팅된 Microsoft Foundry 배포','서버 쪽에서 거부해서 미리 올린다'],
['`CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`를 설정한 경우','tool search가 꺼진 채로 있다'],
['`ToolSearch` 도구를 권한에서 막은 경우','MCP 도구를 미리 올린다'],
['서버 설정에 `alwaysLoad: true`를 둔 경우','그 서버의 도구는 항상 미리 올린다']])
b+=IMG(8,'금_08_ClaudeCode문서_alwaysLoad.png','Claude Code 문서의 "Exempt a server from deferral" 절(영어). 어떤 서버의 도구가 검색 단계 없이 항상 보여야 하면 그 서버 설정에서 alwaysLoad를 true로 둔다. 그러면 ENABLE_TOOL_SEARCH 설정과 상관없이 그 서버의 도구가 컨텍스트에 로드된다. 매 턴 필요한 소수의 도구에만 쓰라고 하며, 미리 올린 도구는 그만큼 대화에 쓸 컨텍스트를 차지한다. 아래에 .mcp.json 예시가 있다',S_MCP)
b+=P('마지막 줄은 일부러 고르는 경우입니다.','자주 쓰는 서버 하나만','미루지 않게 할 수 있습니다.')
b+=CODE('''{
  "mcpServers": {
    "reading-notes": {
      "type": "http",
      "url": "https://mcp.example.com/mcp",
      "alwaysLoad": true
    }
  }
}''',[('"alwaysLoad": true','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 `.mcp.json`)','2번째 줄 `"mcpServers"`: 연결할 MCP 서버들을 적는 자리다','3번째 줄 `"reading-notes"`: 서버에 붙인 이름이다. 예로 지어낸 이름이다','4~5번째 줄: 서버의 종류와 주소다. 주소는 문서의 예시 주소를 그대로 뒀다','6번째 줄 `"alwaysLoad": true`: 이 서버의 도구는 미루지 않고 처음부터 컨텍스트에 올린다')
b+=P('문서는 이 설정을','매 턴 필요한 소수의 도구에만','쓰라고 권합니다.')
b+=P('미리 올린 도구는 그만큼','대화에 쓸 컨텍스트를 차지하기 때문입니다.')
b+=HR()
b+=H1('6. 그래도 0은 아니다')
b+=IMG(9,'금_09_ClaudeCode문서_Reduce_MCP_server_overhead.png','Claude Code 문서 "Manage costs effectively"의 "Reduce MCP server overhead" 절(영어). MCP 도구 정의는 기본으로 미뤄지므로 Claude가 특정 도구를 쓰기 전에는 도구 이름과 서버 안내만 컨텍스트에 들어간다. /context로 무엇이 공간을 쓰는지 본다. 쓸 수 있으면 CLI 도구를 고른다: gh, aws, gcloud, sentry-cli 같은 도구는 도구 목록을 더하지 않아서 MCP 서버보다 컨텍스트 효율이 좋다. 안 쓰는 서버는 끈다: /mcp로 설정된 서버를 보고 쓰지 않는 것을 끈다',S_COST)
b+=P('미룬다고 해서','아무것도 안 들어가는 것은 아닙니다.')
b+=TABLE(['여전히 컨텍스트에 들어가는 것','근거'],[
['도구 이름과 서버 안내','MCP 문서, 용어집'],
['한 번 검색해서 가져온 도구의 정의','Agent SDK 문서: 다음 턴에도 남는다'],
['`alwaysLoad`로 미리 올린 도구','MCP 문서'],
['도구를 호출한 결과','"How Claude Code works": 컨텍스트에는 대화 기록과 명령 출력이 담긴다']])
b+=P('"Explore the context window" 문서에는','입력하기도 전에 로드되는 것들이','나열되어 있습니다.')
b+=P('CLAUDE.md, auto memory,','skill 설명과 함께','**MCP 도구 이름**이 거기에 들어 있습니다.')
b+=P('그러니 예전 메모가','완전히 틀린 말은 아닙니다.','대화 전에 들어가는 것이 있기는 합니다.')
b+=P('**달라진 것은 크기입니다.**','정의 전체가 아니라','이름과 안내만 들어갑니다.')
b+=P('비용 문서가 권하는 것은 세 가지입니다.')
b+=TABLE(['할 일','방법'],[
['무엇이 자리를 쓰는지 본다','`/context`를 실행한다'],
['CLI 도구가 있으면 그쪽을 쓴다','`gh`, `aws`, `gcloud` 같은 도구는 도구 목록을 더하지 않는다'],
['안 쓰는 서버는 끈다','`/mcp`에서 설정된 서버를 보고 끈다']])
b+=P('MCP 문서에는 `/context` 화면에서','미뤄진 도구에 `(deferred)`나','`(loaded on-demand)` 표시가 붙는다고 나옵니다.')
b+=P('이 화면은 직접 찍지 못했습니다.','실제로 몇 토큰이 줄어드는지도','재 보지 않았습니다.')
b+=HR()
b+=H1('7. 예전 메모는 왜 달랐나')
b+=IMG(10,'금_10_ClaudeCode문서_changelog_2_1_7.png','Claude Code changelog의 2.1.7 항목(2026-01-14, 영어). Changed: 모든 사용자에게 MCP tool search의 auto 방식을 기본으로 켰다. MCP 도구 설명이 컨텍스트 윈도우의 10%를 넘으면 미리 올리는 대신 자동으로 미루고 MCPSearch 도구로 찾는다. MCP 도구를 많이 설정한 사용자의 컨텍스트 사용량을 줄인다',S_CHG)
b+=P('changelog를 거슬러 올라가 봤습니다.','2026-01-14의 2.1.7에','이 기능이 기본값이 된 기록이 있습니다.')
b+=P('그런데 그때의 기본값은','지금과 달랐습니다.','**auto 방식이었습니다.**')
b+=P('MCP 도구 설명이 컨텍스트의','10%를 넘을 때만 미뤘다는 뜻입니다.','그보다 적으면 처음부터 올라갔습니다.')
b+=IMG(11,'금_11_도식_기본값의_변화.png','changelog로 본 기본값의 변화. 2.1.7(2026-01-14): auto 방식이 기본값이 됐다. 2.1.9(2026-01-16): auto:N으로 문턱값을 바꿀 수 있게 됐다. 2.1.121(2026-04-28): 서버 설정에 alwaysLoad가 생겼다. 2026-01-14과 2026-09-22 사이 어느 때: 기본값이 auto에서 "모두 미룸"으로 바뀌었으나 changelog에서 그 줄은 찾지 못했다. 2.1.287(2026-10-01): alwaysLoad: false. 2.1.304(2026-10-19): 게이트웨이를 거칠 때도 기본으로 켜짐. 지금 문서(2026-12-13 확인): 설정하지 않으면 MCP 도구를 모두 미룬다')
b+=TABLE(['버전','날짜','바뀐 것'],[
['2.1.7','2026-01-14','auto 방식이 기본값이 됐다 (10%를 넘으면 미룬다)'],
['2.1.9','2026-01-16','`auto:N`으로 문턱값을 바꿀 수 있게 됐다'],
['2.1.121','2026-04-28','서버 설정에 `alwaysLoad`가 생겼다'],
['2.1.287','2026-10-01','`alwaysLoad: false`로 한 서버의 도구를 모두 미룰 수 있게 됐다'],
['2.1.304','2026-10-19','게이트웨이를 거칠 때도 tool search가 기본으로 켜지게 됐다']])
b+=P('지금 문서의 기본값은 "모두 미룸"이고,','auto는 골라서 쓰는 방식입니다.')
b+=P('**기본값이 언제 바뀌었는지는','changelog에서 찾지 못했습니다.**','"확인 필요"로 남깁니다.')
b+=P('제 노트로 좁힐 수 있는 것은','2026-09-22에 읽은 문서에는','이미 바뀌어 있었다는 것까지입니다.')
b+=P('예전 메모의 설명은','auto가 기본값이던 때의 동작과','닮아 있습니다.')
b+=P('이 부분은 제 추론입니다.','그 메모가 어느 버전을 보고 쓴 것인지는','기록에 없습니다.')
b+=HR()
b+=H1('8. 정리')
b+=IMG(12,'금_12_정리카드.png','MCP Tool Search에서 기억할 네 가지. 기본으로 켜져 있다: 설정하지 않아도 MCP 도구의 정의는 미뤄지고, 세션을 시작할 때는 도구 이름과 서버 안내만 들어간다. 그래도 0은 아니다: 이름과 안내는 들어가고 한 번 가져온 정의는 남는다. 바꾸는 곳은 한 군데다: ENABLE_TOOL_SEARCH. 메모에는 날짜와 버전을 적는다: 2026-01에는 auto가 기본값이었다')
b+=TABLE(['예전 메모와 노트','지금 문서로 본 결과','근거'],[
['MCP 도구는 대화 전부터 컨텍스트를 차지한다','반만 맞다. 이름과 서버 안내만 들어가고 정의는 미뤄진다','MCP 문서, "Explore the context window"'],
['기본값이 켜짐이라 따로 켤 필요가 없다','맞다','MCP 문서의 "Configure tool search"'],
['끄려면 `ENABLE_TOOL_SEARCH`를 `false`로 둔다','맞다','같은 절의 표'],
['차지하는 양이 0은 아니다','맞다','비용 문서, 용어집']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인(공식 문서): 설정하지 않으면 MCP 도구의 정의는 미뤄지고 세션을 시작할 때는 도구 이름과 서버 안내만 로드된다. 값은 설정 안 함, `true`, `auto`, `auto:N`, `false` 다섯 가지다','확인(공식 문서): 이전 모델, Azure의 Foundry 배포, `alwaysLoad: true`인 서버 같은 경우에는 정의가 미리 올라간다','확인(공식 문서): 2026-01-14의 2.1.7에서는 auto 방식(10% 문턱값)이 기본값이었다','확인하지 못한 것: `/context`의 실제 화면, 실제로 줄어드는 토큰 수, 기본값이 "모두 미룸"으로 바뀐 버전과 날짜. 이 글에는 직접 실행한 결과가 없다','제 추론: 예전 메모가 auto 방식이 기본값이던 때의 설명이라는 것')
b+=HR()
b+=H1('알게 된 것')
b+=P('**예전 메모는 틀렸다기보다','오래된 것이었습니다.**')
b+=P('도구의 동작은 버전마다 바뀝니다.','같은 문장도 언제 적었느냐에 따라','맞기도 하고 틀리기도 합니다.')
b+=P('**메모에는 날짜와 버전을','같이 적어 두기로 했습니다.**')
b+=P('그리고 "미룬다"는 말이','"안 들어간다"는 뜻이 아니라는 것도','문서를 읽고서야 구분했습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Claude Code 문서 - Connect Claude Code to tools via MCP|https://code.claude.com/docs/en/mcp]]')
b+=P('[[Claude Code 문서 - Glossary|https://code.claude.com/docs/en/glossary]]')
b+=P('[[Claude Code 문서 - Manage costs effectively|https://code.claude.com/docs/en/costs]]')
b+=P('[[Claude Code 문서 - How Claude Code works|https://code.claude.com/docs/en/how-claude-code-works]]')
b+=P('[[Claude Code 문서 - Explore the context window|https://code.claude.com/docs/en/context-window]]')
b+=P('[[Claude Code 문서 - Tools reference|https://code.claude.com/docs/en/tools-reference]]')
b+=P('[[Claude Code 문서 - Environment variables|https://code.claude.com/docs/en/env-vars]]')
b+=P('[[Claude Code 문서 - Claude Code changelog|https://code.claude.com/docs/en/changelog]]')
b+=P('[[Agent SDK 문서 - Scale to many tools with tool search|https://code.claude.com/docs/en/agent-sdk/tool-search]]')
b+=P('[[Model Context Protocol 명세 - Tools|https://modelcontextprotocol.io/specification/2025-06-18/server/tools]]')
b+=P('#ClaudeCode #클로드코드 #MCP #ToolSearch #컨텍스트윈도우 #ENABLE_TOOL_SEARCH #AI에이전트 #토큰절약 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/fri/2026-12-18_금_Claude_Code_MCP_Tool_Search란.html'))
print('ok')
