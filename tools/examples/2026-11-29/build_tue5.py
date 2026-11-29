from lib import *
# 대표 예시: 독서 노트 페이지 화면을 캡처해 "제목 아래 줄을 더 굵게 바꿔 줘"라고 요청. 표시는 [Image #1], 파일 경로 예시는 screenshots/reading-notes.png
T='[AI활용] Claude Code 이미지 붙여넣기 안 될 때: Windows에서는 Ctrl+V가 아니라 Alt+V'
S_CC='출처: Claude Code 공식 문서 "Interactive mode"(code.claude.com/docs/en/interactive-mode), 2026-11-29 캡처. 표의 제목 줄과 해당 행을 따로 찍어 이어 붙였습니다'
S_VT='출처: VS Code 공식 문서 "Terminal Basics"(code.visualstudio.com/docs/terminal/basics), 2026-11-29 캡처'
S_MS='출처: Microsoft 지원 "캡처 도구를 사용하여 스크린샷 캡처"(support.microsoft.com), 2026-11-29 캡처'
S_CW='출처: Claude Code 공식 문서 "Common workflows"(code.claude.com/docs/en/common-workflows), 2026-11-29 캡처. 방법 세 가지와 Tips 상자를 따로 찍어 이어 붙였습니다'
S_KB='출처: Claude Code 공식 문서 "Customize keyboard shortcuts"(code.claude.com/docs/en/keybindings), 2026-11-29 캡처. 표의 제목 줄과 해당 행을 따로 찍어 이어 붙였습니다'
S_RC='공식 문서의 설명([Image #N] 표시)을 바탕으로 다시 그린 입력칸 화면 (재구성, 실제 캡처 아님)'
b=''
b+=IMG(1,'화_01_썸네일.png','대표 이미지(썸네일)')
b+=P('클립보드에 복사한 이미지를','Claude Code에 붙여넣으려고 했습니다.','늘 하던 대로 Ctrl+V를 눌렀는데 붙지 않았습니다.')
b+=P('8월에 이걸 겪고 메모를 한 줄 남겼습니다.')
b+=Q('이미지 클립보드 붙여넣기를 vs code terminal에서 할 때는 ctrl+v가 안되고, alt+v로 해야된다.')
b+=P('해결은 됐지만 이유는 적어 두지 않았습니다.','왜 Ctrl+V가 아닌지,','Alt+V는 누가 정한 것인지.')
b+=P('이번에 공식 문서를 찾아보니','Alt+V는 **문서에 적혀 있는 Windows용 단축키**였고,','이유가 될 만한 문장도 함께 있었습니다.')
b+=P('결론부터 적으면,','**==Windows(와 WSL)에서 Claude Code에 클립보드의 이미지를 붙여넣는 키는 Alt+V입니다. 붙으면 입력칸에 [Image #1]이라는 표시가 생깁니다. Ctrl+V는 글자를 붙여넣을 때만 씁니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-11-29','환경: Windows의 VS Code 통합 터미널에서 실행한 Claude Code (터미널에서 쓰는 CLI). VS Code 확장의 채팅 패널은 화면이 달라 이 글의 범위가 아닙니다','근거: Claude Code 공식 문서 세 쪽(Interactive mode, Common workflows, Customize keyboard shortcuts), VS Code 공식 문서, Microsoft 지원 문서','제 기록은 8월의 한 줄입니다. 이번에 다시 눌러 보며 찍은 화면은 없고, 입력칸 화면 한 장은 문서의 설명대로 다시 그린 것입니다')
b+=HR()
b+=H1('1. 증상')
b+=IMG(2,'화_02_증상과_해결.png','증상과 해결: Windows의 VS Code 터미널에서 Ctrl+V를 누르면 이미지가 붙지 않고, Alt+V를 누르면 [Image #1] 표시가 들어온다. 클립보드에 글자가 아니라 이미지가 있을 때의 이야기',S_RC)
b+=TABLE(['항목','내용'],[
['어디서','Windows, VS Code의 터미널 패널에서 실행한 Claude Code'],
['무엇을','클립보드에 복사한 이미지를 입력칸에 붙여넣으려 했다'],
['누른 키','Ctrl+V'],
['결과','이미지가 붙지 않았다']])
b+=P('**헷갈리는 이유는 글자가 Ctrl+V로 잘 붙기 때문입니다.**','같은 붙여넣기인데','이미지일 때만 키가 다르다는 생각을 하기 어렵습니다.')
b+=HR()
b+=H1('2. 해결: Alt+V')
b+=IMG(3,'화_03_공식문서_단축키표.png','Claude Code 공식 문서 Interactive mode의 General controls 표: Shortcut "Ctrl+V or Cmd+V (iTerm2) or Alt+V (Windows and WSL)", Description "Paste image from clipboard", Context "Inserts an [Image #N] chip at the cursor so you can reference it positionally in your prompt. On WSL, both Ctrl+V and Alt+V are bound; use Alt+V if your terminal intercepts Ctrl+V"',S_CC)
b+=P('Claude Code 공식 문서의 단축키 표에','이미지 붙여넣기가 한 줄로 적혀 있습니다.')
b+=TABLE(['칸','문서의 내용'],[
['단축키','Ctrl+V 또는 Cmd+V(iTerm2) 또는 **Alt+V(Windows와 WSL)**'],
['하는 일','클립보드의 이미지를 붙여넣는다'],
['설명','커서 자리에 `[Image #N]` 표시를 넣는다. 프롬프트 안에서 위치로 가리킬 수 있다'],
['WSL','Ctrl+V와 Alt+V가 둘 다 묶여 있다. 터미널이 Ctrl+V를 가로채면 Alt+V를 쓴다']])
b+=P('그러니까 순서는 이렇습니다.','이미지를 클립보드에 복사한다.','Claude Code 입력칸을 한 번 클릭한다.','**Alt+V**를 누른다.','`[Image #1]`이 보이면 그 뒤에 요청을 적는다.')
b+=CODE('''> [Image #1] 제목 아래 줄을 더 굵게 바꿔 줘''',[('[Image #1]','#faa2c1')])
b+=P('`[Image #1]`이 보이지 않으면','이미지는 들어가지 않은 것입니다.','이 표시가 붙었는지를 확인 기준으로 삼으면 됩니다.')
b+=HR()
b+=H1('3. 왜 Ctrl+V가 아닐까')
b+=IMG(4,'화_04_도식_키가_가는_길.png','누른 키가 Claude Code까지 가는 길: Ctrl+V는 VS Code 터미널의 붙여넣기 단축키라 터미널이 먼저 받고, Windows의 Claude Code에는 Ctrl+V가 이미지 붙여넣기에 묶여 있지 않다. Alt+V는 터미널이 쓰는 키가 아니어서 Claude Code로 넘어가고 chat:imagePaste가 실행돼 [Image #1]이 들어간다. 아래 상자: 문서에 적힌 것과 제 추론을 구분')
b+=P('8월에는 여기서 멈췄습니다.','이번에는 문서 두 개를 나란히 놓고 봤습니다.')
b+=P('**첫 번째 문서: VS Code의 터미널 설명입니다.**')
b+=IMG(5,'화_05_VSCode문서_터미널_붙여넣기.png','VS Code 공식 문서 Terminal Basics의 Copy & paste: 복사와 붙여넣기 단축키는 플랫폼 표준을 따른다. Linux는 Ctrl+Shift+C와 Ctrl+Shift+V, macOS는 Cmd+C와 Cmd+V, Windows는 Ctrl+C와 Ctrl+V',S_VT)
b+=P('"**복사와 붙여넣기 단축키는 플랫폼 표준을 따른다. Windows: Ctrl+C와 Ctrl+V.**"')
b+=P('Windows의 VS Code 터미널에서 Ctrl+V는','터미널이 쓰는 붙여넣기 단축키입니다.')
b+=P('**두 번째 문서: Claude Code의 단축키 표입니다.**','Windows에서 이미지 붙여넣기에 묶인 키는','Alt+V 하나입니다.','WSL 줄에는 이유가 될 만한 문장이 있습니다.','"**터미널이 Ctrl+V를 가로채면 Alt+V를 써라.**"')
b+=BOX('**사실과 추론을 나눠 적습니다**','사실(VS Code 문서): Windows의 터미널에서 Ctrl+V는 붙여넣기 단축키다','사실(Claude Code 문서): Windows와 WSL의 이미지 붙여넣기 기본 단축키는 Alt+V다','추론: Ctrl+V는 터미널이 먼저 받아 "글자 붙여넣기"로 처리하는데, 클립보드에는 글자가 아니라 이미지가 있으니 아무것도 들어오지 않는다. 그래서 Claude Code는 터미널이 쓰지 않는 Alt+V를 따로 잡아 둔 것으로 보인다','"Windows에서 Ctrl+V가 터미널에서 소비된다"는 문장이 문서에 그대로 있는 것은 아닙니다')
b+=P('정리하면 이렇습니다.','**Ctrl+V는 틀린 키가 아니라,','다른 프로그램이 먼저 쓰는 키였습니다.**','터미널 안에서 도는 프로그램은','터미널이 넘겨준 키만 받을 수 있습니다.')
b+=HR()
b+=H1('4. 캡처부터 붙여넣기까지')
b+=H2('4-1. 화면 캡처하기')
b+=IMG(6,'화_06_Microsoft_캡처도구.png','Microsoft 지원 문서 "캡처 도구를 사용하여 스크린샷 캡처": Windows 11 탭, 캡처 도구 창 그림 안에 "Windows 로고 키 + Shift + S를 눌러 캡처 시작"',S_MS)
b+=P('Windows에서 화면의 일부를 찍는 단축키는','**Windows 로고 키 + Shift + S**입니다.','Microsoft 지원 문서에 이렇게 적혀 있습니다.','"**Windows 로고 키 + Shift + S를 눌러 캡처 도구 오버레이를 열어 이미지 스냅샷을 캡처합니다.**"')
b+=TABLE(['캡처 종류','문서의 설명'],[
['자유형','개체 주위에 자유형 도형을 그린다'],
['사각형','커서를 끌어서 사각형을 그린다'],
['창','캡처하려는 창을 선택한다'],
['전체 화면','전체 화면을 캡처한다']])
b+=BOX('**클립보드에 들어갔는지**','같은 문서의 바로 가기 키 표에는 캡처 도구 창에서 Ctrl+C를 누르면 "캡처 내용을 클립보드로 복사"한다고 적혀 있습니다','찍는 순간 자동으로 클립보드에 들어가는지는 이 문서에 문장이 없어 확인이 필요합니다. 붙지 않으면 캡처 도구 창에서 Ctrl+C를 한 번 누르고 다시 해 봅니다','Print Screen(PrtSc) 키는 "전체 화면을 찍어 클립보드에 놓는다"고 적혀 있습니다')
b+=H2('4-2. 입력칸에 붙이기')
b+=P('VS Code의 터미널 패널을 한 번 클릭합니다.','**Alt+V**를 누릅니다.','`[Image #1]`이 생겼는지 봅니다.')
b+=H2('4-3. 요청 적기')
b+=P('표시 뒤에 하고 싶은 말을 적고 Enter를 누릅니다.','공식 문서에는 이런 예시 문장이 실려 있습니다.')
b+=TABLE(['문서의 예시','쓰임'],[
['What does this image show?','이미지가 무엇인지 묻기'],
['Describe the UI elements in this screenshot','스크린샷의 화면 요소 설명받기'],
['Here\'s a screenshot of the error. What\'s causing it?','오류 화면을 보여 주고 원인 묻기'],
['Generate CSS to match this design mockup','디자인 시안에 맞는 CSS 받기']])
b+=P('화면이 생각과 다르게 보일 때 쓰기 좋습니다.','"제목 밑줄이 얇아 보인다"를 글로 설명하는 것보다','**찍어서 보여 주는 편이 빠릅니다.**')
b+=HR()
b+=H1('5. 붙여넣기 말고 두 가지 방법')
b+=IMG(7,'화_07_공식문서_이미지_넣는_세가지.png','Claude Code 공식 문서 Common workflows의 Work with images: 1 Add an image to the conversation — 방법 세 가지: Claude Code 창에 이미지를 끌어다 놓기, 이미지를 복사해 CLI에 Ctrl+V(Windows와 WSL은 Alt+V)로 붙여넣기, 이미지 경로를 Claude에게 알려 주기("Analyze this image: /path/to/your/image.png"). Tips: Claude가 [Image #1]처럼 이미지를 언급하면 Cmd+Click(Mac)이나 Ctrl+Click(Windows/Linux)으로 기본 뷰어에서 열 수 있다',S_CW)
b+=P('공식 문서는 이미지를 넣는 방법을 세 가지로 적습니다.')
b+=TABLE(['방법','문서의 설명','메모'],[
['끌어다 놓기','이미지를 Claude Code 창에 끌어다 놓는다','VS Code 문서에는 "터미널에 파일을 끌어다 놓으면 그 경로가 입력된다"고 적혀 있다'],
['붙여넣기','복사한 이미지를 Ctrl+V로, Windows와 WSL에서는 Alt+V로 붙여넣는다','이 글의 주제'],
['경로 알려 주기','이미지 경로를 적어 준다','붙여넣기가 안 되는 환경에서도 쓸 수 있다']])
b+=P('세 번째는 이미지를 파일로 저장해 두고','경로를 문장에 적는 방식입니다.')
b+=CODE('''> screenshots/reading-notes.png 를 보고 제목 아래 줄을 더 굵게 바꿔 줘''',[('screenshots/reading-notes.png','#faa2c1')])
b+=P('**붙여넣기가 안 되는 환경이면 이 방법으로 돌아가면 됩니다.**')
b+=BOX('끌어다 놓기와 경로 적기는 이번에 직접 해 보지 않았습니다. 문서에 적힌 내용입니다')
b+=P('같은 문서의 Tips에는 이런 줄도 있습니다.','"**Claude가 [Image #1]처럼 이미지를 언급하면, Windows에서는 Ctrl+클릭으로 기본 뷰어에서 열 수 있다.**"','여러 장을 넣었을 때','어느 이미지 이야기인지 확인하는 용도입니다.')
b+=HR()
b+=H1('6. 환경별 단축키')
b+=IMG(8,'화_08_환경별_단축키.png','이미지 붙여넣기 키 정리: 기본은 Ctrl+V, macOS의 iTerm2는 Cmd+V, Windows는 Alt+V, WSL은 Ctrl+V와 Alt+V 둘 다. 붙이면 커서 자리에 [Image #N] 표시가 들어간다')
b+=P('PC를 두 대 쓰거나 Mac을 쓰는 사람과 이야기할 때','서로 말이 엇갈릴 수 있는 부분입니다.','**상대가 Ctrl+V로 된다고 해도 틀린 말이 아닙니다.**','환경이 다를 뿐입니다.')
b+=P('비슷하게 생긴 표시가 하나 더 있습니다.','긴 글을 붙여넣으면 입력칸에 이런 것이 뜹니다.')
b+=CODE('''[Pasted text #1 +120 lines]''')
b+=P('공식 문서에 따르면','800자를 넘거나 세 줄을 넘는 글을 붙여넣으면','입력칸이 이렇게 접어서 보여 줍니다.','보낼 때는 전체 내용이 그대로 갑니다.')
b+=TABLE(['표시','무엇을 붙였을 때','키 (Windows)'],[
['`[Image #1]`','클립보드의 이미지','Alt+V'],
['`[Pasted text #1 +120 lines]`','긴 글','Ctrl+V']])
b+=HR()
b+=H1('7. 키를 바꾸고 싶다면')
b+=IMG(9,'화_09_공식문서_imagePaste_설정.png','Claude Code 공식 문서 Customize keyboard shortcuts의 Chat actions 표: Action chat:imagePaste, Default "Ctrl+V (Alt+V on Windows and WSL)", Description "Paste image from clipboard. On WSL, both shortcuts are bound by default"',S_KB)
b+=P('Alt+V가 손에 익지 않으면 바꿀 수 있습니다.','이미지 붙여넣기의 동작 이름은','`chat:imagePaste`입니다.')
b+=TABLE(['항목','문서의 내용'],[
['설정 파일','`~/.claude/keybindings.json`'],
['여는 방법','Claude Code에서 `/keybindings` 실행. 파일이 없으면 만들어 준다'],
['적용','파일을 고치면 자동으로 감지해 적용한다. 다시 시작할 필요가 없다'],
['동작 이름','`chat:imagePaste` (Chat 맥락)']])
b+=CODE('''{
  "bindings": [
    {
      "context": "Chat",
      "bindings": {
        "alt+i": "chat:imagePaste"
      }
    }
  ]
}''',[('"chat:imagePaste"','#faa2c1'),('"Chat"','#ffd43b')])
b+=BOX('**줄 단위로 보면**','`"bindings"`: 묶음의 목록. 맥락별로 블록을 하나씩 둔다','`"context": "Chat"`: 이 블록이 적용되는 곳. Chat은 메인 입력칸이다','`"alt+i": "chat:imagePaste"`: 왼쪽이 누를 키, 오른쪽이 실행할 동작','문서의 형식대로 쓴 예시이고, 직접 적용해 보지는 않았습니다. 고른 키를 터미널이 먼저 쓰고 있으면 3번과 같은 일이 다시 생깁니다')
b+=HR()
b+=H1('8. 그래도 안 될 때 확인할 것')
b+=BOX('제가 겪은 것은 "Ctrl+V가 안 된다" 하나입니다. 아래는 공식 문서를 바탕으로 정리한 확인 순서입니다')
b+=TABLE(['확인할 것','이유'],[
['클립보드에 이미지가 있는가','캡처 도구 창에서 Ctrl+C를 눌러 다시 복사해 본다'],
['터미널에 포커스가 있는가','편집기 창이 선택돼 있으면 키가 편집기로 간다. 터미널 패널을 한 번 클릭한다'],
['누른 키가 Alt+V인가','Windows와 WSL의 기본 키다. 키를 바꿨다면 `~/.claude/keybindings.json`을 본다'],
['WSL인가','Ctrl+V와 Alt+V가 둘 다 묶여 있다. Ctrl+V가 안 되면 Alt+V'],
['그래도 안 되면','이미지를 파일로 저장하고 경로를 적는다']])
b+=HR()
b+=H1('9. 정리')
b+=IMG(10,'화_10_정리카드.png','정리 카드: 이미지 붙여넣기는 Alt+V(Windows와 WSL), 붙으면 [Image #1]이 보인다, 방법은 세 가지(끌어다 놓기·붙여넣기·경로 적기), 키는 바꿀 수 있다(chat:imagePaste, ~/.claude/keybindings.json)')
b+=TABLE(['8월에 적어 둔 것','이번에 확인한 것'],[
['VS Code 터미널에서 ctrl+v가 안 된다','Windows의 VS Code 터미널에서 Ctrl+V는 터미널의 붙여넣기 단축키다 (VS Code 문서)'],
['alt+v로 해야 된다','Windows와 WSL의 이미지 붙여넣기 기본 단축키가 Alt+V다 (Claude Code 문서)'],
['(적지 않음) 붙었는지 어떻게 아는가','입력칸에 `[Image #N]` 표시가 생긴다'],
['(적지 않음) 다른 방법','끌어다 놓기, 파일 경로 적기. 키는 `chat:imagePaste`로 바꿀 수 있다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인됨(공식 문서): Windows와 WSL의 단축키 Alt+V, `[Image #N]` 표시, 이미지를 넣는 세 가지 방법, `chat:imagePaste`와 설정 파일 위치, Windows 로고 키 + Shift + S','확인됨(제 기록): Windows의 VS Code 터미널에서 Ctrl+V로는 안 붙고 Alt+V로 붙었다','추론: Ctrl+V가 안 되는 이유(터미널이 먼저 받는다). 두 문서를 이어서 낸 설명입니다','확인하지 못함: 이번에 다시 눌러 보지는 않았습니다. 캡처 직후 자동으로 클립보드에 들어가는지, 끌어다 놓기가 VS Code 터미널에서 어떻게 동작하는지는 직접 확인이 필요합니다')
b+=HR()
b+=H1('알게 된 것')
b+=P('**"이렇게 하면 된다"만 적어 둔 메모에는','이유가 빠져 있었습니다.**','문서를 찾아보니 그 키가 적힌 자리와','이유가 될 만한 문장이 함께 있었습니다.')
b+=P('**키가 안 먹을 때는 "누가 먼저 받는가"를 보면 됩니다.**','키보드와 프로그램 사이에는 터미널이 있고,','터미널은 자기 단축키를 먼저 챙깁니다.')
b+=P('**그리고 확인 기준이 생겼습니다.**','`[Image #1]`이 보이면 붙은 것이고,','안 보이면 안 붙은 것입니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Claude Code 공식 문서 - Interactive mode (General controls)|https://code.claude.com/docs/en/interactive-mode#general-controls]]')
b+=P('[[Claude Code 공식 문서 - Common workflows (Work with images)|https://code.claude.com/docs/en/common-workflows#work-with-images]]')
b+=P('[[Claude Code 공식 문서 - Customize keyboard shortcuts|https://code.claude.com/docs/en/keybindings]]')
b+=P('[[Claude Code 공식 문서 - Configure your terminal (Paste large content)|https://code.claude.com/docs/en/terminal-config#paste-large-content]]')
b+=P('[[VS Code 공식 문서 - Terminal Basics (Copy & paste)|https://code.visualstudio.com/docs/terminal/basics#_copy-paste]]')
b+=P('[[Microsoft 지원 - 캡처 도구를 사용하여 스크린샷 캡처|https://support.microsoft.com/ko-kr/windows/apps/use-snipping-tool-to-capture-screenshots]]')
b+=P('#ClaudeCode #클로드코드 #이미지붙여넣기 #AltV #VSCode터미널 #스크린샷 #Windows #단축키 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/tue/2026-12-01_화_ClaudeCode_이미지_붙여넣기_AltV.html'))
print('ok')
