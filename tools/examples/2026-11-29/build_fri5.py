from lib import *
# 대표 예시: 프로젝트 reading-notes, 훅 스크립트 .claude/hooks/guard.py, 설정 .claude/settings.json, 시험 입력 hook-tests/*.json
# 막는 규칙 세 가지: components/ui/ 수정, middleware.ts 만들기, .tsx에 asChild 쓰기
T='[AI활용] Claude Code hooks 사용법: PreToolUse로 실수를 미리 막기, permissions.deny와의 차이'
S_HG='출처: Claude Code 공식 문서 "Automate actions with hooks"(code.claude.com/docs/en/hooks-guide)의 Block edits to protected files, 2026-11-29 캡처. 설명과 1단계를 따로 찍어 이어 붙였습니다'
S_HG2='출처: Claude Code 공식 문서 "Automate actions with hooks"(code.claude.com/docs/en/hooks-guide)의 Block edits to protected files, 2026-11-29 캡처. 3단계와 4단계 뒤의 설명을 따로 찍어 이어 붙였습니다'
S_HR='출처: Claude Code 공식 문서 "Hooks reference"(code.claude.com/docs/en/hooks)의 PreToolUse input, 2026-11-29 캡처. 세 부분을 따로 찍어 이어 붙였습니다'
S_HR2='출처: Claude Code 공식 문서 "Hooks reference"(code.claude.com/docs/en/hooks)의 Block the action when a hook fails, 2026-11-29 캡처. 설명과 예시를 따로 찍어 이어 붙였습니다'
S_PM='출처: Claude Code 공식 문서 "Configure permissions"(code.claude.com/docs/en/permissions)의 Extend permissions with hooks, 2026-11-29 캡처. 앞부분과 "A blocking hook" 문단을 따로 찍어 이어 붙였습니다'
S_X='샌드박스(리눅스, Python 3.13.18)에서 실제로 실행한 출력을 옮긴 화면. Claude Code 세션 안에서 훅이 걸린 화면이 아니라, 문서가 안내하는 방법대로 스크립트에 입력 JSON을 직접 넣은 결과입니다'
S_D='샌드박스(리눅스)에 설치된 Claude Code 2.1.332에서 claude doctor를 실제로 실행한 출력 가운데 해당 구간만 옮긴 화면. 긴 줄은 나눠 적었고, ①은 같은 항목을 알리는 두 줄 가운데 둘째 줄입니다'
VI='#d0bfff'
YE='#ffe066'
b=''
b+=IMG(1,'금_01_썸네일.png','대표 이미지(썸네일)')
b+=P('Claude Code에게 일을 맡기다 보면','"거기는 건드리지 마"라고','미리 말해 두고 싶은 곳이 생깁니다.')
b+=P('8월에 만들던 개인 블로그 프로젝트에는','그런 실수를 막는 훅이 하나 있었습니다.','노트에는 이렇게 적어 뒀습니다.')
b+=Q('이 훅은 Claude Code가 다음 실수를 하기 전에 자동으로 막는 안전장치다.','1. components/ui/ 직접 수정','2. Base UI에 없는 Radix식 asChild 사용','3. Next.js 16 프로젝트에 옛 방식인 middleware.ts 생성')
b+=P('그런데 정리해 둔 노트에는','빈칸이 두 개 남아 있었습니다.')
b+=TABLE(['노트에 비어 있던 것','이 글에서 찾은 답'],[
['훅을 settings.json 어디에 어떤 형식으로 등록하는가','`hooks` → 이벤트 이름 → `matcher` → 실행할 명령 순서로 적는다'],
['permissions의 deny와는 무엇이 다른가','deny는 경로·명령 패턴으로 막고, 훅은 스크립트가 판단해 이유와 함께 막는다. 함께 걸면 막는 쪽이 이긴다']])
b+=P('이번에 공식 문서로 두 빈칸을 채웠습니다.')
b+=P('결론부터 적으면,','**==PreToolUse 훅은 Claude가 도구를 쓰기 직전에 내 스크립트를 먼저 돌리는 장치입니다. 스크립트가 종료 코드 2로 끝나면 그 도구 호출은 멈추고, stderr에 쓴 이유가 Claude에게 전달됩니다. permissions.deny는 경로나 명령 패턴으로 막는 규칙이고, 둘은 함께 쓸 수 있습니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-11-29','대상: Claude Code 2.1.332 (설정 검사에 쓴 버전). `onFailure`는 2.1.295 이상에서 쓸 수 있다고 문서에 적혀 있습니다','근거: Claude Code 공식 문서 네 쪽(Automate actions with hooks, Hooks reference, Configure permissions, Common workflows)과 Next.js 공식 문서','제 기록은 "프로젝트에 세 가지 실수를 막는 훅이 있었다"는 노트 한 단락입니다. 그 훅은 셸 스크립트였고 원본은 노트에 없습니다. 이 글의 `guard.py`는 같은 세 가지를 막도록 공식 문서의 형식대로 새로 쓴 것입니다','직접 확인한 것: 스크립트에 입력 JSON을 넣었을 때의 종료 코드, `claude doctor`의 설정 검사 결과 (둘 다 리눅스 샌드박스)','확인하지 못한 것: Claude Code 세션 안에서 훅이 실제로 걸리는 화면, Windows에서의 실행. Windows에 관한 내용은 문서에 적힌 설명입니다')
b+=HR()
b+=H1('1. 훅이 끼어드는 자리')
b+=IMG(2,'금_02_도식_훅이_끼어드는_자리.png','PreToolUse 훅의 위치: Claude가 Edit나 Write로 파일을 고치려 하면 훅이 먼저 돈다. 종료 코드 2면 거기서 멈추고 stderr의 이유가 Claude에게 간다. 종료 코드 0이면 권한 규칙(deny, ask, allow 순서)을 보고, deny에 걸리지 않으면 도구가 실행된다')
b+=P('훅(hook)은 Claude Code가 일하는 중간의','정해진 시점에 내 명령을 끼워 넣는 기능입니다.','그 시점을 **이벤트**라고 부릅니다.')
b+=TABLE(['이벤트','문서의 설명'],[
['`PreToolUse`','도구 호출이 실행되기 전. 막을 수 있다'],
['`PostToolUse`','도구 호출이 성공한 뒤'],
['`Notification`','Claude Code가 알림을 보낼 때'],
['`Stop`','Claude가 응답을 마쳤을 때']])
b+=P('이벤트는 이보다 훨씬 많습니다.','그중 **"하기 전에 막는다"에 쓰는 것이','PreToolUse**입니다.','PostToolUse는 이미 실행된 뒤라 되돌릴 수 없습니다.')
b+=P('훅과 Claude Code는','네 가지 통로로 말을 주고받습니다.')
b+=TABLE(['통로','방향','내용'],[
['stdin','Claude Code → 훅','어떤 도구를 어떤 입력으로 쓰려는지 담은 JSON'],
['종료 코드','훅 → Claude Code','0은 이의 없음, 2는 막기'],
['stderr','훅 → Claude','막은 이유. Claude가 읽고 방법을 바꾼다'],
['stdout','훅 → Claude Code','더 세밀하게 정할 때 쓰는 JSON']])
b+=P('**종료 코드 0은 허락이 아닙니다.**','문서의 표현으로는 "결정 없음"입니다.','그 뒤의 권한 확인은 평소대로 거칩니다.')
b+=HR()
b+=H1('2. 공식 문서의 예시부터')
b+=IMG(3,'금_03_공식문서_보호파일_훅_스크립트.png','Claude Code 공식 문서 Block edits to protected files: .env, package-lock.json, .git/ 같은 파일을 Edit와 Write 도구가 고치지 못하게 막는 예시. 1단계 Create the hook script — .claude/hooks/protect-files.sh. stdin의 JSON에서 jq로 tool_input.file_path를 꺼내고, 보호 패턴과 일치하면 Blocked 메시지를 stderr에 쓰고 exit 2, 아니면 exit 0',S_HG)
b+=P('공식 문서에 거의 같은 예시가 있습니다.','`.env` 같은 파일을 고치지 못하게 막는 훅입니다.')
b+=TABLE(['순서','스크립트가 하는 일'],[
['1','stdin으로 들어온 JSON에서 `tool_input.file_path`를 꺼낸다'],
['2','보호할 패턴 목록과 견줘 본다'],
['3','걸리면 이유를 stderr에 쓰고 종료 코드 2, 아니면 0']])
b+=IMG(4,'금_04_공식문서_훅_등록과_주의.png','같은 예시의 3단계 Register the hook: .claude/settings.json의 hooks 안에 PreToolUse, matcher는 Edit|Write, type은 command. 4단계 Test the hook. 아래 문단: Claude는 셸 명령으로는 여전히 보호 파일을 바꿀 수 있고, 그 일부를 막으려면 permissions.deny에 Edit deny 규칙을 더한다',S_HG2)
b+=P('등록은 `.claude/settings.json`에 합니다.','눈여겨볼 곳은 맨 아래 두 문단입니다.')
b+=P('"**Claude는 셸 명령으로는 여전히 그 파일을 바꿀 수 있다. 그런 명령의 일부를 막으려면 permissions.deny에 경로별 Edit deny 규칙을 더하라.**"')
b+=P('훅만으로는 끝나지 않는다는 말을','문서가 먼저 하고 있습니다.','이 이야기는 7번에서 이어 갑니다.')
b+=HR()
b+=H1('3. 내 프로젝트의 규칙으로 바꿔 쓰기')
b+=P('문서의 예시는 bash와 `jq`로 되어 있습니다.','저는 파이썬으로 다시 썼습니다.','이유는 두 가지입니다.')
b+=TABLE(['이유','근거'],[
['`jq`는 따로 설치해야 하는 도구다','문서의 문제 해결 절에 "jq를 설치하거나 Python이나 Node.js로 JSON을 읽어라"고 적혀 있다'],
['경로뿐 아니라 내용도 봐야 한다','세 번째 규칙은 새로 들어갈 코드에 `asChild`가 있는지를 봐야 한다']])
b+=P('이 글에서는 `reading-notes`라는 예시 프로젝트에','`guard.py`라는 이름으로 만들어 설명합니다.','막을 것은 노트에 적힌 세 가지입니다.')
b+=TABLE(['규칙','보는 것','막는 이유'],[
['`components/ui/` 아래는 고치지 않는다','파일 경로','여러 화면이 함께 쓰는 기초 부품이라, 잘못 고치면 여러 곳이 함께 깨진다'],
['`middleware.ts`는 만들지 않는다','파일 이름','Next.js 문서에 이 파일 규칙은 더 이상 권장되지 않고 proxy로 이름이 바뀌었다고 적혀 있다'],
['`.tsx`에 `asChild`를 쓰지 않는다','새로 들어갈 내용','이 프로젝트의 Button에는 그 속성이 없고 `render`를 쓴다']])
b+=IMG(5,'금_05_공식문서_PreToolUse_입력과_Windows_경로.png','Claude Code 공식 문서 Hooks reference의 PreToolUse input: PreToolUse 훅은 tool_name, tool_input, tool_use_id를 받는다. Write, Edit, Read의 tool_input.file_path는 항상 절대 경로이고, Windows에서는 역슬래시로 온다. 슬래시로 쓴 비교는 역슬래시 경로와 일치하지 않으므로 먼저 바꿔서 비교한다. 아래는 Windows에서 Write 호출이 넘겨주는 JSON 예시',S_HR)
b+=P('스크립트를 쓰기 전에 봐야 할 문서가 하나 있습니다.','**훅이 받는 입력의 모양**입니다.')
b+=TABLE(['문서의 내용','스크립트에 반영한 것'],[
['`file_path`는 항상 절대 경로로 온다','경로의 앞이 아니라 중간 조각(`/components/ui/`)으로 비교한다'],
['Windows에서는 역슬래시로 온다','슬래시로 바꾼 뒤 비교한다'],
['슬래시로 쓴 비교는 역슬래시 경로와 일치하지 않고, 도구 호출은 그대로 진행된다','바꾸지 않으면 훅이 있어도 아무것도 막지 못한다'],
['Write는 `content`, Edit는 `new_string`에 새 내용이 담긴다','두 칸을 모두 본다']])
b+=P('아래가 `.claude/hooks/guard.py` 전체입니다.')
b+=CODE(r'''# Claude Code PreToolUse 훅: 파일을 고치기 전에 프로젝트 규칙을 검사한다
# 통과면 종료 코드 0, 막을 때는 이유를 stderr에 쓰고 종료 코드 2
import json
import sys


def find_problem(tool_input: dict) -> str | None:
    """막아야 하면 이유를, 괜찮으면 None을 돌려준다."""
    path = str(tool_input.get("file_path", "")).replace("\\", "/")  # Windows의 역슬래시를 슬래시로
    name = path.rsplit("/", 1)[-1]  # 경로의 마지막 조각 = 파일 이름
    # 새로 들어갈 내용: Write는 content, Edit는 new_string에 담겨 온다
    new_text = str(tool_input.get("content") or tool_input.get("new_string") or "")

    if "/components/ui/" in path:
        return "components/ui/는 직접 고치지 않습니다. components/common/에 새로 만드세요."
    if name == "middleware.ts":
        return "middleware.ts는 만들지 않습니다. proxy.ts를 쓰세요."
    if name.endswith(".tsx") and "asChild" in new_text:
        return "Button에 asChild는 없습니다. render 속성을 쓰세요."
    return None


def main() -> int:
    sys.stderr.reconfigure(encoding="utf-8")  # 한글 이유가 깨지지 않도록 출력 인코딩을 고정
    try:
        event = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        problem = find_problem(event["tool_input"])
    except Exception as exc:  # 입력을 읽지 못하면 통과시키지 않고 막는다
        print(f"guard.py가 입력을 읽지 못했습니다 ({type(exc).__name__})", file=sys.stderr)
        return 2
    if problem is None:
        return 0
    print(f"막음: {problem}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())''',[('return 2',YE),('return 0',VI),('.replace("\\\\", "/")',YE)])
b+=BOX('**줄 단위로 보면**','`import json`, `import sys`: 표준 라이브러리만 쓴다. 훅이 어떤 파이썬으로 실행될지는 PATH에 달려 있어서, 따로 설치할 것이 없게 했다','`tool_input.get("file_path", "")`: 고치려는 파일의 경로를 꺼낸다',r'`.replace("\\", "/")`: 역슬래시를 슬래시로 바꾼다. 문서에 적힌 방법 그대로다','`path.rsplit("/", 1)[-1]`: 마지막 슬래시 뒤의 조각, 곧 파일 이름','`tool_input.get("content") or tool_input.get("new_string")`: 새로 들어갈 내용을 꺼낸다','`"/components/ui/" in path`: 경로 중간에 이 조각이 있는지 본다','`sys.stderr.reconfigure(encoding="utf-8")`: 이유를 한글로 쓰므로 출력 인코딩을 UTF-8로 고정했다','`sys.stdin.buffer.read().decode("utf-8")`: 입력도 UTF-8로 읽는다','`except Exception`: 입력을 읽지 못하면 통과시키지 않고 종료 코드 2로 막는다. 이유는 6번에서 설명한다','`return 0`, `return 2`: 0이면 이의 없음, 2면 막기','`sys.exit(main())`: main이 돌려준 숫자를 종료 코드로 삼는다')
b+=BOX('인코딩을 고정한 두 줄은 Windows에서 한글이 깨질 가능성에 대비한 것입니다. Windows에서 실제로 돌려 보지는 못했습니다')
b+=HR()
b+=H1('4. settings.json에 등록하기')
b+=IMG(6,'금_06_도식_settings_json_해부.png','.claude/settings.json의 훅 등록 구조: hooks 안에 이벤트 이름 PreToolUse, 그 안에 matcher "Edit|Write"와 hooks 배열. 배열 안에는 type "command", command "python", args에 ${CLAUDE_PROJECT_DIR}/.claude/hooks/guard.py, onFailure "block"')
b+=P('노트에 비어 있던 첫 번째 빈칸의 답입니다.','훅은 설정 파일의 `hooks` 칸에 적습니다.')
b+=CODE('''{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/guard.py"],
            "onFailure": "block"
          }
        ]
      }
    ]
  }
}''',[('"PreToolUse"',VI),('"Edit|Write"',YE),('"onFailure": "block"',YE)])
b+=TABLE(['키','뜻'],[
['`hooks`','훅 설정을 모두 담는 칸. 이벤트마다 그 안에 칸을 하나씩 둔다'],
['`PreToolUse`','이벤트 이름. 도구를 쓰기 직전'],
['`matcher`','`Edit|Write`는 Edit나 Write 도구일 때만 훅을 돌린다는 뜻. 대소문자를 가린다. 없으면 그 이벤트마다 매번 돈다'],
['`type`','`command`는 내 PC에서 명령을 실행하는 훅'],
['`command`와 `args`','`args`가 있으면 셸을 거치지 않고 프로그램을 바로 실행한다. 문서는 경로 자리표시자를 쓸 때 이 방식을 권한다'],
['`${CLAUDE_PROJECT_DIR}`','세션을 시작한 프로젝트 루트로 바뀌는 자리표시자'],
['`onFailure`','훅이 실패했을 때 도구 호출을 막을지(`block`) 그대로 둘지(`continue`)']])
b+=BOX('문서의 3단계 예시는 `command` 한 줄에 경로를 따옴표로 감싸 적는 방식입니다. 이 글의 설정은 같은 문서의 `onFailure` 예시(`"command": "node"`, `"args": [...]`)를 본떠 `node`를 `python`으로 바꾼 것입니다','Windows에서 `args` 방식은 `command`가 실제 실행 파일(.exe)이어야 한다고 문서에 적혀 있습니다. `python`이 그 조건에 맞는지는 Windows에서 확인하지 못했습니다')
b+=P('어느 파일에 적느냐에 따라','적용되는 범위가 달라집니다.')
b+=TABLE(['파일','적용 범위','공유'],[
['`~/.claude/settings.json`','내 모든 프로젝트','안 된다. 내 PC에만 있다'],
['`.claude/settings.json`','이 프로젝트','된다. 저장소에 올릴 수 있다'],
['`.claude/settings.local.json`','이 프로젝트','안 된다. Claude Code가 저장하면서 Git 무시 목록에 넣는다']])
b+=P('프로젝트의 규칙은 두 번째 파일에 둡니다.','저장소에 함께 올라가므로','같이 일하는 사람에게도 똑같이 적용됩니다.')
b+=P('등록됐는지는 Claude Code 안에서','`/hooks`를 입력해 봅니다.','문서에 따르면 훅이 이벤트별로 묶여 보이고,','설정 파일을 고치면 보통은 자동으로 다시 읽습니다.')
b+=BOX('`/hooks` 화면은 이번에 직접 열어 보지 못했습니다. 문서에 적힌 확인 방법입니다','설정 파일의 JSON에는 주석과 마지막 쉼표를 쓸 수 없다고 문서에 적혀 있습니다')
b+=HR()
b+=H1('5. 스크립트만 따로 시험하기')
b+=P('훅은 결국','"JSON을 받아 종료 코드를 내는 프로그램"입니다.','그래서 Claude Code 없이도 시험할 수 있습니다.','문서의 문제 해결 절에 방법이 적혀 있습니다.')
b+=CODE('''echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | ./my-hook.sh
echo $? # Check the exit code''')
b+=P('시험용 입력을 파일로 다섯 개 만들었습니다.','문서의 Windows 예시처럼 경로는 역슬래시로 적었습니다.','그중 세 번째 파일입니다.')
b+=CODE(r'''{
  "hook_event_name": "PreToolUse",
  "tool_name": "Edit",
  "tool_input": {
    "file_path": "C:\\work\\reading-notes\\app\\page.tsx",
    "old_string": "<Button>홈으로</Button>",
    "new_string": "<Button asChild><Link href=\"/\">홈으로</Link></Button>"
  }
}''',[('asChild',YE)])
b+=IMG(7,'금_07_실행결과_guard_테스트.png','guard.py에 시험 입력 다섯 개를 넣은 결과: components/ui/ 아래 파일 쓰기는 exit=2, middleware.ts 쓰기는 exit=2, asChild가 든 수정은 exit=2, render를 쓴 수정은 exit=0, JSON이 아닌 입력은 "입력을 읽지 못했습니다"와 함께 exit=2',S_X)
b+=TABLE(['입력','기대','결과'],[
['`components/ui/button.tsx`에 Write','막힘','exit=2'],
['`middleware.ts`에 Write','막힘','exit=2'],
['`app/page.tsx`에 `asChild`가 든 Edit','막힘','exit=2'],
['`app/page.tsx`에 `render`를 쓴 Edit','통과','exit=0'],
['JSON이 아닌 입력','막힘','exit=2']])
b+=P('다섯 개 모두 기대한 대로 나왔습니다.','역슬래시로 적은 경로도 제대로 걸렸습니다.')
b+=BOX('`<`로 파일을 넣는 명령은 Git Bash나 macOS·리눅스 터미널 기준입니다. PowerShell용 명령은 확인하지 못해 적지 않았습니다')
b+=HR()
b+=H1('6. 훅은 고장 나면 통과된다')
b+=P('문서에서 꼭 짚고 넘어갈 부분입니다.','**막는 신호는 종료 코드 2 하나뿐입니다.**')
b+=TABLE(['종료 코드','문서의 분류','도구 호출'],[
['0','성공','진행. 권한 확인은 그대로 거친다'],
['2','막는 오류','멈춘다. stderr가 이유가 된다'],
['그 밖 (1 등)','막지 않는 오류','진행. 화면에 hook error 알림만 남는다']])
b+=P('파이썬 스크립트는 예외로 죽으면','종료 코드 1을 냅니다.','확인해 봤습니다.')
b+=CODE('''$ echo 'not json' | python -c "import json,sys; json.load(sys.stdin)"; echo "exit=$?"
Traceback (most recent call last):
  ...
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
exit=1''',[('exit=1',YE)])
b+=BOX('Traceback의 가운데 줄은 줄였습니다')
b+=P('막으려고 만든 스크립트가 고장 나면','**오히려 전부 통과시키는 셈**입니다.','그래서 두 겹으로 막았습니다.')
b+=TABLE(['어디서','어떻게'],[
['스크립트 안','입력을 읽다 실패하면 `except`에서 이유를 쓰고 종료 코드 2를 돌려준다'],
['설정 파일','`"onFailure": "block"`. 스크립트를 찾지 못하거나 0과 2가 아닌 코드로 끝나도 막는다']])
b+=IMG(8,'금_08_공식문서_onFailure.png','Claude Code 공식 문서 Hooks reference의 Block the action when a hook fails: 대부분의 이벤트에서 훅이 실패하거나 시간을 넘겨도 Claude Code는 그대로 실행한다. 막으려면 "onFailure": "block"을 둔다. Claude Code v2.1.295 이상. 예시 설정은 command "node", args에 ${CLAUDE_PROJECT_DIR}/.claude/hooks/check-command.js, onFailure "block"',S_HR2)
b+=P('문서의 문장을 옮기면 이렇습니다.','"**대부분의 이벤트에서 훅이 실패하거나 시간을 넘기면 Claude Code는 그대로 실행한다. 경로가 틀렸거나 죽는 정책 훅은 모든 것을 통과시킨다.**"')
b+=H2('6-1. 설정 파일 검사받기')
b+=IMG(9,'금_09_실행결과_claude_doctor.png','claude doctor 실행 결과 세 가지: ① onFailure 값을 blok으로 잘못 적으면 Invalid settings — Expected one of "continue", "block" ② deny 규칙을 Write로 적으면 Permission rules that may not work as written — Edit 규칙을 쓰라는 안내 ③ 이 글의 설정 파일은 지적이 0건',S_D)
b+=P('설정을 형식에 맞게 썼는지는','터미널에서 `claude doctor`로 볼 수 있습니다.','현재 폴더의 설정 파일을 읽고 틀린 곳을 알려 줍니다.')
b+=TABLE(['일부러 틀리게 쓴 것','claude doctor의 지적'],[
['`"onFailure": "blok"`','Invalid value. "continue"와 "block" 가운데 하나여야 한다'],
['`"args"`를 배열이 아닌 문자열로','Expected array, but received string'],
['deny 규칙을 `Write(/components/ui/{**})`로','파일 권한 검사에 걸리지 않는다. `Edit(/components/ui/{**})`를 쓰라']])
b+=P('이 글의 설정 파일은 지적 없이 통과했습니다.','다만 이것은 **형식이 맞다는 확인**입니다.','훅이 실제로 걸리는지는','Claude Code 안에서 봐야 합니다.')
b+=HR()
b+=H1('7. permissions.deny와 무엇이 다른가')
b+=P('노트에 비어 있던 두 번째 빈칸입니다.','경로로 막는 두 규칙은 deny로도 적을 수 있습니다.')
b+=CODE('''{
  "permissions": {
    "deny": [
      "Edit(/components/ui/**)",
      "Edit(/middleware.ts)"
    ]
  }
}''',[('"Edit(/components/ui/**)"',YE),('"Edit(/middleware.ts)"',YE)])
b+=BOX('**줄 단위로 보면**','`permissions.deny`: 막을 규칙의 목록','`Edit(...)`: 파일을 고치는 기본 도구 전부에 적용된다. Write로 새 파일을 만드는 것도 여기에 들어간다','`/components/ui/{**}`: 맨 앞의 `/`는 컴퓨터의 루트가 아니라 이 설정 파일이 속한 프로젝트의 루트다. `{**}`는 그 아래 전부','문서의 문법대로 적은 예시이고 `claude doctor`의 검사는 통과했습니다. 실제로 막히는 화면은 확인하지 못했습니다')
b+=IMG(10,'금_10_공식문서_권한규칙과_훅의_우선순위.png','Claude Code 공식 문서 Configure permissions의 Extend permissions with hooks: PreToolUse 훅은 권한 확인 창보다 먼저 돈다. 훅의 결정은 권한 규칙을 건너뛰지 못한다 — deny 규칙에 걸리면 훅이 allow를 내도 막힌다. 막는 훅은 allow 규칙보다 앞선다 — 종료 코드 2는 권한 규칙을 보기 전에 도구 호출을 멈춘다',S_PM)
b+=P('둘의 관계는 권한 문서에 적혀 있습니다.')
b+=TABLE(['문서의 문장','뜻'],[
['PreToolUse 훅의 결정은 권한 규칙을 건너뛰지 못한다','훅이 허용을 내도 deny 규칙에 걸리면 막힌다'],
['막는 훅은 allow 규칙보다 앞선다','종료 코드 2면 권한 규칙을 보기도 전에 멈춘다'],
['훅의 deny는 모든 권한 모드에서 유지된다','권한 확인을 건너뛰는 모드에서도 막힌다']])
b+=IMG(11,'금_11_도식_훅과_deny_비교.png','PreToolUse 훅과 deny 규칙 비교: 적는 것(스크립트 / 규칙 문자열), 판단 기준(입력 JSON을 읽고 스크립트가 정함 / 도구 이름과 경로·명령 패턴), 막을 때(이유가 Claude에게 간다 / 이유를 적는 자리가 없다), 순서(권한 규칙보다 먼저 / deny, ask, allow 중 첫째), 서로의 관계(훅이 막으면 allow가 있어도 막힌다 / 훅이 허용해도 deny는 그대로), 빈틈(셸 명령은 못 본다 / 파일을 직접 여는 스크립트는 못 막는다)')
b+=P('**가장 큰 차이는 "이유"입니다.**','deny 규칙은 무엇을 막을지만 적습니다.','훅은 막으면서','**대신 어떻게 하라는 말**을 함께 돌려줍니다.')
b+=P('**두 번째 차이는 "무엇을 볼 수 있느냐"입니다.**','세 번째 규칙처럼 내용을 봐야 하는 일은','스크립트인 훅이 맡기 좋습니다.')
b+=BOX('문서에는 deny 규칙이 도구 입력의 값을 `Tool(param:value)` 꼴로 맞출 수 있다고도 적혀 있습니다. 편집 내용에 이 방식을 쓰는 예시는 문서에 없어 확인하지 못했고, 이 글에서는 내용 검사를 훅으로 했습니다')
b+=H2('7-1. 서로의 빈틈')
b+=TABLE(['상황','훅 (Edit|Write에 건 경우)','deny 규칙'],[
['Edit·Write 도구로 고친다','본다','막는다'],
['셸 명령으로 고친다 (`sed`, `>` 등)','보지 못한다. Bash에도 훅을 걸어야 한다','Claude Code가 분석할 수 있는 명령이면 적용된다'],
['스크립트가 파일을 직접 연다','보지 못한다','적용되지 않는다'],
['`@파일`로 내용을 끌어온다 (읽기)','도구 호출이 아니어서 훅이 돌지 않는다','Read deny 규칙에 걸리면 내용을 넣지 않는다']])
b+=P('그래서 문서의 안내도 "둘 중 하나"가 아닙니다.','훅으로 막고,','같은 경로에 Edit deny 규칙을 더하라고 적혀 있습니다.')
b+=P('둘을 함께 걸어도 서로 풀어 주지 않습니다.','**막는 쪽이 이깁니다.**')
b+=HR()
b+=H1('8. 정리')
b+=IMG(12,'금_12_정리카드.png','정리 카드: 경로만으로 정해지는 금지는 deny 규칙(Edit로 적는다), 내용을 봐야 하거나 이유를 알려 줄 때는 PreToolUse 훅, 둘을 함께 걸어도 된다(막는 쪽이 이긴다), 훅은 고장 나면 통과된다(onFailure block), Windows에서는 경로가 역슬래시로 온다, 고쳤으면 JSON을 넣어 보고 claude doctor와 /hooks로 확인한다')
b+=TABLE(['노트','이번에 확인한 것'],[
['빈칸: 훅을 어디에 어떤 형식으로 등록하는가','설정 파일의 `hooks` → `PreToolUse` → `matcher`와 `hooks` 배열. 프로젝트 규칙은 `.claude/settings.json`에 둔다'],
['적혀 있던 것: 종료 코드 0은 통과, 2는 차단','맞다. 다만 0은 허락이 아니라 "이의 없음"이고, 1 같은 다른 코드는 막지 않는다'],
['빈칸: deny와 무엇이 다른가','deny는 패턴으로 막는 규칙, 훅은 스크립트가 판단해 이유와 함께 막는 장치. 함께 걸면 막는 쪽이 이긴다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인됨(공식 문서): 훅의 등록 형식, 종료 코드 0·2·그 밖의 뜻, 입력 JSON의 모양과 Windows의 역슬래시 경로, `onFailure`, 권한 규칙과 훅의 우선순위, Edit 규칙의 경로 문법','확인됨(실행): `guard.py`에 시험 입력 다섯 개를 넣었을 때의 종료 코드와 메시지, 예외로 죽은 파이썬의 종료 코드 1, `claude doctor`의 설정 검사 결과','제 기록: 프로젝트에 세 가지 실수를 막는 훅이 있었다는 노트 한 단락','확인하지 못함: Claude Code 세션 안에서 훅이 걸리는 화면과 `/hooks` 화면, deny 규칙이 실제로 막는 화면, Windows에서의 실행(파이썬 실행 파일 이름, 한글 인코딩, PowerShell 명령)','제 프로젝트에 있던 원래 훅의 내용은 노트에 없어 견주지 못했습니다')
b+=HR()
b+=H1('알게 된 것')
b+=P('**훅은 "하지 마"를 말로 부탁하는 대신,','할 수 없게 만들어 두는 장치였습니다.**','그리고 막을 때 이유를 함께 돌려줄 수 있습니다.')
b+=P('**막는 신호는 종료 코드 2 하나입니다.**','스크립트가 죽으면 1이 나오고,','1은 막지 못합니다.')
b+=P('**deny 규칙과 훅은 고르는 것이 아니라 겹치는 것입니다.**','경로는 deny 규칙에 맡기고,','사정을 봐야 하는 일은 훅에 맡깁니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Claude Code 공식 문서 - Automate actions with hooks (Block edits to protected files)|https://code.claude.com/docs/en/hooks-guide#block-edits-to-protected-files]]')
b+=P('[[Claude Code 공식 문서 - Hooks reference (PreToolUse input)|https://code.claude.com/docs/en/hooks#pretooluse-input]]')
b+=P('[[Claude Code 공식 문서 - Hooks reference (Block the action when a hook fails)|https://code.claude.com/docs/en/hooks#block-the-action-when-a-hook-fails]]')
b+=P('[[Claude Code 공식 문서 - Configure permissions (Extend permissions with hooks)|https://code.claude.com/docs/en/permissions#extend-permissions-with-hooks]]')
b+=P('[[Claude Code 공식 문서 - Configure permissions (Read and Edit)|https://code.claude.com/docs/en/permissions#read-and-edit]]')
b+=P('[[Claude Code 공식 문서 - Common workflows (Reference files and directories)|https://code.claude.com/docs/en/common-workflows#reference-files-and-directories]]')
b+=P('[[Next.js 공식 문서 - proxy.js|https://nextjs.org/docs/app/api-reference/file-conventions/proxy]]')
b+=P('#ClaudeCode #클로드코드 #hooks #PreToolUse #permissions #settingsjson #훅 #AI코딩 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/fri/2026-12-04_금_ClaudeCode_hooks_PreToolUse_사용법.html'))
print('ok')
