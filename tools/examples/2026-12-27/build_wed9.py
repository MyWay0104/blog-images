from lib import *
# 대표 예시: 독서 노트 카드 한 장(책 제목 "달리기 입문서", 인용문 한 줄, 버튼 두 개)에 tweakcn의 Vintage Paper 테마를 두 가지 방법(통째로 덮어쓰기, 색 토큰만 병합)으로 입혀 Chromium에서 비교했다(globals.css, merge_tokens.py, build.mjs, check_theme.py).
T='[AI활용] tweakcn 사용법: Tailwind CSS·shadcn/ui 테마를 코드로 가져와 적용하기'
S_RUN='실제로 실행한 출력을 옮겨 그린 터미널 화면(Python 3.13.18, pydantic 2.13.5, Node.js 22.23.5, Tailwind CSS 4.3.3, Chromium 158, 리눅스, 2026-12-27 실행)'
S_TW='출처: tweakcn 공식 사이트'
S_SH='출처: shadcn/ui 공식 문서'
b=''
b+=IMG(1,'수_01_썸네일.png','대표 이미지(썸네일)')
b+=P('Claude에게 이런 부탁을 한 적이 있습니다.')
b+=Q('이전에 내가 css 테마 설정할 수 있는','사이트 있었는데 찾아줄래?','tailwindcss 기반인데 코드만 가져오면','바로 테마별로 적용할 수가 있었거든')
b+=P('써 본 적은 있는데','이름이 기억나지 않았습니다.')
b+=P('예전에 개인 블로그를 만들며 적어 둔','노트를 찾아보니 이름이 있었습니다.','**tweakcn**입니다.')
b+=P('결론부터 적으면,','**==tweakcn은 테마를 눈으로 고르고','CSS 코드로 내보내는 편집기입니다.==**')
b+=P('내보낸 코드는 CSS 변수 묶음입니다.','새 프로젝트면 명령 한 줄로 받고,','이미 만든 프로젝트면 **색 값만** 옮깁니다.')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-27','대상: tweakcn 공식 사이트(첫 화면, FAQ, 테마 편집기), shadcn/ui 공식 문서(Theming, CLI), Tailwind CSS 공식 문서(Dark mode)','출발점: Claude와 나눈 대화의 질문, 그리고 개인 블로그를 만들며 적어 둔 학습 노트(2026년 8월). **노트의 내용은 공식 사이트와 문서로 다시 확인했습니다**','직접 해 본 것: 이 글을 쓰며 tweakcn 편집기를 열어 Vintage Paper 테마를 고르고 Code 창의 CSS를 받았습니다. 그 CSS를 Tailwind CSS 4.3.3으로 컴파일해 Chromium 158에서 적용값을 읽었습니다','실행하지 않은 것: **`npx shadcn@latest add` 명령은 실행하지 않았습니다.** 패키지를 새로 설치할 수 없는 환경이어서 공식 문서의 설명만 옮겼습니다. shadcn/ui 컴포넌트도 설치하지 않았고, 같은 토큰 클래스(`bg-primary` 등)를 쓴 HTML 카드로 확인했습니다','예제에서 뺀 것: shadcn/ui 기본 테마 CSS의 `@import "shadcn/tailwind.css"` 줄, chart와 sidebar 토큰','환경: Python 3.13.18, pydantic 2.13.5, Node.js 22.23.5, 리눅스','예시: 독서 노트 카드 한 장(책 제목, 인용문 한 줄, 버튼 두 개)')
b+=HR()
b+=H1('1. tweakcn이란: shadcn/ui 테마 편집기')
b+=IMG(2,'수_02_도식_고르고_내보내고_넣는다.png','tweakcn을 쓰는 흐름을 세 칸으로 그린 도식. 1 고르기: 테마 편집기에서 미리 만들어진 테마를 고르거나 색, 모서리, 글꼴을 화면을 보며 바꾼다. 2 내보내기: Code 창에서 CSS 변수 묶음이 나온다. :root와 .dark에 색 값이 들어 있다. 3 넣기: 내 프로젝트의 CSS에 명령 한 줄로 받거나, 복사해서 색 토큰만 옮긴다')
b+=IMG(3,'수_03_tweakcn_첫_화면.png','tweakcn 첫 화면의 가운데 부분(영어). 큰 제목 Design Your Perfect shadcn/ui Theme, 그 아래 색과 글꼴과 레이아웃을 실시간 미리보기로 고칠 수 있고 가입이 필요 없다는 설명, Start Customizing과 Browse Community 버튼, Real-time Preview, Export to Tailwind, Beautiful Presets 세 가지 표시',S_TW+'(tweakcn.com), 2026-12-27 캡처. 편집기에서 고른 테마(Vintage Paper)가 사이트에 적용된 상태입니다. 위쪽 메뉴 줄은 뺐습니다')
b+=P('사이트의 FAQ는 이렇게 소개합니다.')
b+=P('**tweakcn은 shadcn/ui 컴포넌트를 위한','시각적 테마 편집기다.**','테마를 눈으로 고치고 코드를 내보낸다.')
b+=TABLE(['FAQ의 질문','답 (제가 옮긴 것)'],[
['무료인가','핵심 기능은 무료다. AI 기능을 위한 Pro 요금제가 따로 있다'],
['Pro에는 무엇이 있나','이미지나 프롬프트로 테마를 만드는 AI 기능, 여러 테마의 클라우드 저장'],
['Tailwind v4를 지원하나','v3와 v4를 모두 지원한다. OKLCH, HSL 등 여러 색 형식을 쓸 수 있다'],
['기존 프로젝트에 쓸 수 있나','쓸 수 있다. 만들어진 설정을 기존 프로젝트에 복사하면 된다']])
b+=P('첫 화면에는 가입 없이','쓸 수 있다고 적혀 있습니다.','편집기도 로그인 없이 열렸습니다.')
b+=P('shadcn/ui 문서에는 shadcn/create라는','자체 도구도 안내되어 있습니다.','이 글에서는 써 보지 않았습니다.')
b+=HR()
b+=H1('2. 쓰는 순서: 고르고, 고치고, 내보낸다')
b+=P('사이트가 안내하는 순서는 세 단계입니다.')
b+=TABLE(['단계','사이트의 설명','편집기에서 하는 일'],[
['1. Select Preset','미리 만든 테마로 시작한다','왼쪽 위의 테마 이름을 눌러 목록에서 고른다'],
['2. Customize','색, 모서리, 글꼴을 눈으로 조정한다','왼쪽 패널의 Colors, Typography, Other에서 값을 바꾼다'],
['3. Export Code','코드를 프로젝트에 복사한다','오른쪽 위의 Code를 눌러 나오는 창에서 복사한다']])
b+=IMG(4,'수_04_tweakcn_편집기와_테마_목록.png','tweakcn 테마 편집기 화면의 왼쪽 부분. 왼쪽 위의 테마 이름(Default)을 눌러 목록이 열린 상태다. 검색 칸, 43 themes 표시, Built-in Themes 아래에 Default, Amber Minimal, Amethyst Haze, Bold Tech, Bubblegum, Caffeine, Candyland 같은 테마 이름이 색 견본 네 개와 함께 나열되어 있다. 오른쪽에는 미리보기 카드가 보인다',S_TW+'의 테마 편집기(tweakcn.com/editor/theme), 2026-12-27 캡처. 위쪽 메뉴 줄과 화면 오른쪽은 뺐습니다')
b+=P('편집기를 열면 왼쪽에 색 항목이,','오른쪽에 미리보기가 있습니다.')
b+=P('왼쪽 위의 테마 이름을 누르면','목록이 나옵니다.','제가 열었을 때는 43개였습니다.')
b+=P('종이 느낌의 **Vintage Paper**를','골라 봤습니다.')
b+=IMG(5,'수_05_tweakcn_Vintage_Paper_적용.png','Vintage Paper 테마를 고른 뒤의 편집기 윗부분. 화면 전체가 베이지와 갈색으로 바뀌었다. 왼쪽 패널의 PRIMARY 항목에 Background #a67c52, Foreground #ffffff가 보이고 SECONDARY에는 #e2d8c3, #5c4d3f가 보인다. 위쪽 줄에는 라이트와 다크 전환 스위치, Reset, Import, Share, Save, Code 버튼이 있고, 오른쪽 미리보기의 카드와 그래프도 같은 색으로 바뀌어 있다',S_TW+'의 테마 편집기, 2026-12-27 캡처. 위쪽 메뉴 줄과 화면 아래쪽은 뺐습니다')
b+=P('고르는 순간','편집기 화면 전체가 그 테마로 바뀝니다.','미리보기의 카드와 그래프도 함께 바뀝니다.')
b+=P('왼쪽 패널에는','Primary의 배경색이 `#a67c52`,','글자색이 `#ffffff`로 보입니다.')
b+=P('여기서 값을 직접 고칠 수도 있습니다.','이 글에서는 고치지 않고','그대로 내보냈습니다.')
b+=IMG(6,'수_06_tweakcn_Code_창.png','Code 버튼을 누르면 열리는 Theme Code 창. 맨 위에 pnpm, npm, yarn, bun 탭이 있고 npm 탭에 npx shadcn@latest add https://tweakcn.com/r/themes/vintage-paper.json 명령이 보인다. 그 아래에 Tailwind v4와 oklch 선택 상자, index.css와 layout.tsx (Next.js) 탭, Copy 버튼이 있다. 코드 영역에는 @import "tailwindcss", @custom-variant dark, :root 블록의 --background, --foreground, --card, --primary 같은 변수가 oklch 값으로 적혀 있다',S_TW+'의 테마 편집기, 2026-12-27 캡처')
b+=P('오른쪽 위의 **Code**를 누르면','Theme Code 창이 열립니다.')
b+=TABLE(['창에 있는 것','내용'],[
['맨 위의 명령','pnpm, npm, yarn, bun 탭. npm 탭은 `npx shadcn@latest add` 뒤에 테마 주소가 붙는다'],
['버전 선택','Tailwind v3, Tailwind v4'],
['색 형식 선택','hex, rgb, hsl, oklch'],
['코드 탭','`index.css`와 `layout.tsx (Next.js)`. 오른쪽에 Copy 버튼']])
b+=P('코드를 가져오는 길이','이 창 안에 두 가지 있습니다.','맨 위의 **명령**과 아래의 **Copy**입니다.')
b+=HR()
b+=H1('3. 내보낸 코드는 CSS 변수 묶음이다')
b+=P('`index.css` 탭의 코드를 받아 보니','173줄이었습니다.','(Tailwind v4, oklch로 내보낸 경우)')
b+=IMG(7,'수_07_도식_내보낸_코드의_덩어리.png','내보낸 CSS 173줄을 여섯 덩어리로 나눈 도식. @import "tailwindcss": Tailwind CSS를 불러온다. 이미 내 파일에 있는 줄이다. @custom-variant dark: .dark 클래스가 붙었을 때를 다크 모드로 삼는다. :root 블록: 라이트 모드의 실제 값. 색 32개와 글꼴, 모서리, 그림자가 들어 있다. .dark 블록: 다크 모드의 실제 값. 같은 이름에 다른 색을 준다. @theme inline: 변수를 Tailwind의 클래스 이름과 잇는다. --primary가 bg-primary가 된다. @layer base: 테두리 색과 body의 배경색, 글자색을 기본으로 정한다. 테마의 색은 :root와 .dark 두 덩어리에 있다')
b+=CODE('''@import "tailwindcss";

@custom-variant dark (&:is(.dark *));

:root {
  --background: oklch(0.9582 0.0152 90.2357);
  --foreground: oklch(0.3760 0.0225 64.3434);
  --primary: oklch(0.6180 0.0778 65.5444);
  --primary-foreground: oklch(1.0000 0 0);
  --radius: 0.25rem;
}

.dark {
  --background: oklch(0.2747 0.0139 57.6523);
  --primary: oklch(0.7264 0.0581 66.6967);
}

@theme inline {
  --color-background: var(--background);
  --color-primary: var(--primary);
}''',[(':root','#ffd43b'),('.dark {','#ffd43b')])
b+=BOX('**줄 단위로 보면** (내보낸 `index.css`에서 몇 줄만 골라 옮긴 것. 실제로는 블록마다 줄이 훨씬 많다)','`@import "tailwindcss";`: Tailwind CSS를 불러온다','`@custom-variant dark (&:is(.dark *));`: `dark:`로 시작하는 클래스가 `.dark` 클래스 안쪽에서 적용되게 한다. Tailwind 문서에 따르면 기본은 운영체제의 다크 모드 설정을 따른다','`:root { ... }`: 문서 전체에 적용되는 CSS 변수를 정한다. 라이트 모드의 값이다','`--primary: oklch(0.6180 0.0778 65.5444);`: `--`로 시작하면 CSS 변수다. `oklch()`는 밝기, 색의 진하기, 색상각 세 숫자로 색을 적는 방식이다','`--primary-foreground`: primary 색 위에 올라가는 글자와 아이콘의 색이다','`.dark { ... }`: `.dark` 클래스가 붙은 요소 안에서 같은 이름의 변수에 다른 값을 준다','`@theme inline { --color-primary: var(--primary); }`: 변수를 Tailwind의 색 이름과 잇는다. 이 줄이 있어야 `bg-primary` 같은 클래스를 쓸 수 있다')
b+=P('눈여겨볼 것은 두 가지입니다.')
b+=P('첫째, **테마의 실제 색 값은','`:root`와 `.dark`에 있습니다.**')
b+=P('둘째, 이름이 **둘씩 짝**입니다.','`primary`는 바탕색,','`primary-foreground`는 그 위의 글자색입니다.')
b+=HR()
b+=H1('4. 이 코드는 어디에 들어가는가')
b+=IMG(8,'수_08_shadcn문서_CSS_변수로_테마.png','shadcn/ui 문서 Theming 페이지의 두 부분을 이어 붙인 것(영어). 위: 테마에 CSS 변수를 쓰고 권장한다, 이렇게 하면 background, foreground, primary 같은 의미 있는 테마 토큰을 컴포넌트가 기본으로 쓰며 CSS에서 그 토큰을 바꾸면 컴포넌트의 클래스를 다시 쓰지 않고도 앱의 모양이 바뀐다. 아래: Theme Tokens 항목. 이 토큰들은 CSS 파일의 :root와 .dark 아래에 있다',S_SH+'(ui.shadcn.com/docs/theming), 2026-12-27 캡처. 두 부분을 이어 붙였습니다')
b+=P('shadcn/ui 문서는 테마에','CSS 변수를 쓰기를 권합니다.')
b+=P('`background`, `primary` 같은 토큰을','컴포넌트가 기본으로 쓰고,','**CSS에서 그 값을 바꾸면 모양이 바뀝니다.**')
b+=P('컴포넌트의 클래스를','다시 쓸 필요가 없다고 합니다.')
b+=P('토큰이 있는 곳도 적혀 있습니다.','**내 CSS 파일의 `:root`와 `.dark` 아래**입니다.')
b+=IMG(9,'수_09_shadcn문서_Token_Convention.png','shadcn/ui 문서 Theming 페이지의 Token Convention 항목(영어). 의미를 가진 background와 foreground 짝을 쓴다, 기본 토큰이 바탕색을 정하고 -foreground 토큰이 그 위의 글자와 아이콘 색을 정한다, 바탕 토큰에서는 background라는 접미사를 뺀다(primary는 primary-foreground와 짝이다). 예시 변수 --primary: oklch(0.205 0 0), --primary-foreground: oklch(0.985 0 0)와, bg-primary text-primary-foreground 클래스를 쓴 div 예시',S_SH+'(ui.shadcn.com/docs/theming), 2026-12-27 캡처')
b+=P('짝을 이루는 이름의 규칙도','문서에 그대로 있습니다.')
b+=P('기본 토큰이 바탕색이고,','`-foreground`가 붙은 토큰이','그 위의 글자와 아이콘 색입니다.')
b+=P('예전 노트에는 이렇게 적어 두었습니다.')
b+=BOX('**블로그에 테마를 입히며 적어 둔 것** (2026년 8월 노트)','TweakCN이 만든 색상표는 shadcn 패키지 내부에 저장되는 것이 아니다','주로 `app/globals.css`의 CSS 변수로 들어가고, Tailwind와 shadcn 컴포넌트가 그 변수를 함께 사용한다')
b+=P('문서의 설명과 맞습니다.','**테마는 설치하는 것이 아니라','내 CSS 파일에 적히는 값입니다.**')
b+=P('문서의 예시 설정(`components.json`)에도','CSS 파일의 위치가','`app/globals.css`로 적혀 있습니다.')
b+=HR()
b+=H1('5. 가져오는 방법은 두 가지')
b+=IMG(10,'수_10_shadcn문서_CLI_add.png','shadcn/ui 문서 CLI 페이지의 add 항목(영어). add 명령으로 컴포넌트와 의존성을 프로젝트에 더한다는 설명, 명령 예시 pnpm dlx shadcn@latest add [component], 사용법 shadcn add [options] [components...]. Arguments의 components 설명은 name, url or local path to component. 옵션 목록에는 -y --yes, -o --overwrite(이미 있는 파일을 덮어쓴다, 기본값 false), -c --cwd, -a --all, -p --path, -s --silent, --dry-run(파일을 쓰지 않고 바뀔 내용을 미리 본다), --diff(파일의 차이를 보여 준다), --view, -h --help가 있다',S_SH+'(ui.shadcn.com/docs/cli), 2026-12-27 캡처')
b+=P('첫 번째는 **명령으로 받는 방법**입니다.')
b+=P('shadcn CLI의 `add` 명령은','컴포넌트 이름뿐 아니라','**URL도 받는다**고 문서에 적혀 있습니다.')
b+=P('tweakcn이 주는 명령은','테마의 주소를 `add`에 넘기는 것입니다.')
b+=CODE('''npx shadcn@latest add https://tweakcn.com/r/themes/vintage-paper.json''')
b+=P('**이 명령은 실행하지 않았습니다.**','어떤 파일을 어떻게 바꾸는지는','이 글에서 확인하지 못했습니다.')
b+=P('문서의 옵션 목록에는','미리 보는 옵션이 있습니다.')
b+=TABLE(['옵션','문서의 설명 (제가 옮긴 것)'],[
['`--dry-run`','파일을 쓰지 않고 바뀔 내용을 미리 본다'],
['`--diff [path]`','파일의 차이를 보여 준다'],
['`-o, --overwrite`','이미 있는 파일을 덮어쓴다. 기본값은 false']])
b+=P('두 번째는 **복사해서 옮기는 방법**입니다.','Code 창의 Copy로 코드를 받아','내 CSS 파일에 직접 넣습니다.')
b+=IMG(11,'수_11_도식_가져오는_두_가지_방법.png','가져오는 두 가지 방법을 나란히 놓은 도식. 방법 1 명령으로 받기: npx shadcn@latest add 뒤에 테마 주소를 붙인다. 맞는 경우는 새 프로젝트, 지킬 것이 아직 없을 때. shadcn CLI의 add는 이름 대신 URL도 받고 --dry-run, --diff로 미리 볼 수 있다. 방법 2 복사해서 옮기기: Code 창의 Copy로 받아 내 globals.css와 비교하고 색 토큰만 옮긴다. 맞는 경우는 이미 만든 프로젝트, 전용 CSS가 쌓여 있을 때. 통째로 붙여 넣으면 내 파일에만 있던 규칙이 사라진다. 어느 쪽이 더 정식인가가 아니라 지금 파일을 얼마나 보존해야 하는가로 고른다')
b+=P('어느 쪽을 고를지는','노트에 이렇게 적어 두었습니다.')
b+=BOX('**두 방법의 선택 기준** (2026년 8월 노트)','새 프로젝트: `npx shadcn ... add <테마 URL>` 방식이 빠르다','이미 기능과 전용 CSS가 많은 프로젝트: 텍스트로 내보낸 뒤 색상 토큰만 비교·병합하는 편이 안전하다','명령어가 더 정식이고 텍스트가 임시 방식인 것이 아니다. 현재 파일을 얼마나 보존해야 하는지가 선택 기준이다')
b+=P('왜 그런지를','작은 예제로 다시 확인했습니다.')
b+=HR()
b+=H1('6. 직접 해 보기: 통째로 덮어쓰기와 색 토큰만 병합')
b+=P('독서 노트 카드 한 장을 만들었습니다.','기존 CSS는 shadcn/ui 문서의','기본 테마(neutral)에서 가져왔습니다.')
b+=P('거기에 **이 프로젝트에만 있는 규칙**을','세 개 더했습니다.')
b+=CODE('''/* ---- 여기부터 이 프로젝트에만 있는 규칙 ---- */
.note-body {
  line-height: 1.9; /* 글 본문 줄 간격 */
}
.note-body h3 {
  scroll-margin-top: 5rem; /* 목차 링크로 이동할 때 고정 헤더에 가리지 않게 */
}
.note-body blockquote {
  border-left: 4px solid var(--primary); /* 인용문 왼쪽 선 */
  padding-left: 1rem;
}''')
b+=P('이 파일에 Vintage Paper 테마를','두 가지 방법으로 넣었습니다.')
b+=TABLE(['방법','한 일','쓴 CSS 파일'],[
['통째로 덮어쓰기','내보낸 CSS를 그대로 쓴다','`tweakcn-export.css`'],
['색 토큰만 병합','`:root`와 `.dark`에서 색 값만 옮긴다','`globals.merged.css`']])
b+=P('병합은 손으로 해도 되지만','작은 스크립트로 만들었습니다.','무엇을 바꿨는지 남기기 위해서입니다.')
b+=CODE(r'''TOKEN = re.compile(r"^\s*(--[\w-]+)\s*:\s*(.+?);\s*$", re.M)
COLOR = re.compile(r"^(oklch|oklab|hsl|rgb|lab|lch)\(.*\)$|^#[0-9a-fA-F]{3,8}$")


class BlockReport(BaseModel):
    """블록 하나(:root 또는 .dark)에서 한 일."""

    selector: str
    replaced: list[str]          # 값을 바꾼 토큰
    only_in_export: list[str]    # 내보낸 CSS에만 있어서 넣지 않은 토큰
    not_color: list[str]         # 색이 아니라서 건드리지 않은 토큰


def merge_block(base: str, export: str, selector: str) -> tuple[str, BlockReport]:
    """기존 CSS의 selector 블록에 내보낸 CSS의 색 토큰 값을 옮긴다."""
    b0, b1 = block_range(base, selector)
    e0, e1 = block_range(export, selector)
    new_values = dict(TOKEN.findall(export[e0:e1]))
    old_names = [name for name, _ in TOKEN.findall(base[b0:b1])]
    report = BlockReport(selector=selector, replaced=[], only_in_export=[], not_color=[])

    def swap(match: re.Match[str]) -> str:
        name, old = match.group(1), match.group(2)
        new = new_values.get(name)
        if new is None or new == old:
            return match.group(0)
        if not COLOR.match(new):
            report.not_color.append(name)
            return match.group(0)
        report.replaced.append(name)
        return match.group(0).replace(old, new)

    body = TOKEN.sub(swap, base[b0:b1])
    report.only_in_export = [n for n in new_values if n not in old_names]
    return base[:b0] + body + base[b1:], report''',[('merge_block','#ffd43b'),('swap','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 `merge_tokens.py`의 일부. 전체는 79줄)','`TOKEN`: `--이름: 값;` 꼴의 줄을 찾는 정규식이다. 괄호 두 쌍이 이름과 값을 따로 잡는다. `re.M`은 `^`와 `$`가 줄마다 맞게 한다','`COLOR`: 값이 `oklch(...)`, `hsl(...)`, `#a67c52` 같은 색인지 보는 정규식이다','`class BlockReport(BaseModel)`: 블록 하나에서 한 일을 담는 Pydantic 모델이다. 필드의 이름과 타입을 적어 두면 값이 그 모양인지 검사해 준다','`block_range(base, selector)`: `:root {`처럼 시작하는 블록의 본문 범위를 찾는다. 블록이 없으면 `ValueError`로 멈춘다','`dict(TOKEN.findall(export[e0:e1]))`: 내보낸 CSS의 블록에서 (이름, 값) 짝을 모두 찾아 사전으로 만든다','`def swap(match)`: 기존 CSS의 토큰 한 줄마다 불리는 함수다. 돌려주는 글자로 그 줄이 바뀐다','`if new is None or new {==} old`: 내보낸 CSS에 없는 이름이거나 값이 같으면 그 줄을 그대로 둔다','`if not COLOR.match(new)`: 새 값이 색이 아니면(예: `--radius`) 바꾸지 않고 목록에만 적는다','`TOKEN.sub(swap, base[b0:b1])`: 블록 안의 모든 토큰 줄에 `swap`을 적용한다','`base[:b0] + body + base[b1:]`: 블록 밖의 글자는 한 글자도 건드리지 않고 다시 이어 붙인다')
b+=IMG(12,'수_12_터미널_색_토큰만_병합하고_컴파일.png','터미널 화면 두 개. 첫째는 python merge_tokens.py globals.css tweakcn-export.css globals.merged.css 의 출력: :root에서 값을 바꾼 토큰 18개, 넣지 않은 토큰 33개(내보낸 CSS에만 있음, --destructive-foreground, --chart-1, --chart-2 등), 건드리지 않은 토큰 1개(색이 아님, --radius). .dark에서 값을 바꾼 토큰 18개, 넣지 않은 토큰 32개, 건드리지 않은 토큰 0개. globals.merged.css에 썼고 줄 수는 92에서 92로 유지. 둘째는 node build.mjs를 세 번 실행한 출력: globals.css는 dist/before.css 10746자, tweakcn-export.css는 dist/overwritten.css 14169자, globals.merged.css는 dist/merged.css 11160자, 클래스 이름은 모두 27개',S_RUN)
b+=P('`:root`와 `.dark`에서','각각 18개의 값을 바꿨습니다.')
b+=P('`--radius`는 색이 아니어서','건드리지 않았습니다.')
b+=P('내보낸 CSS에만 있는 토큰은','넣지 않고 목록만 보여 줍니다.','넣을지는 사람이 보고 정합니다.')
b+=P('줄 수는 92줄 그대로입니다.','기존 파일은 고치지 않고','결과를 새 파일에 썼습니다.')
b+=P('세 가지 CSS를 각각 컴파일해','같은 카드를 브라우저로 열었습니다.')
b+=IMG(13,'수_13_실제_화면_덮어쓰기와_병합.png','같은 독서 노트 카드를 세 가지 CSS로 그린 실제 브라우저 화면. 1 기존(원래의 globals.css): 흰 바탕에 검은 버튼, 모서리가 둥글고 인용문 왼쪽에 선이 있다. 2 통째로 덮어씀(내보낸 CSS를 그대로): 베이지 바탕에 갈색 버튼으로 바뀌었지만 모서리가 4px로 각지고 인용문의 선과 줄 간격이 사라졌다. 3 색 토큰만 병합: 베이지 바탕에 갈색 버튼으로 바뀌었고 둥근 모서리, 인용문의 선, 줄 간격은 그대로다','Chromium 158이 실제로 그린 화면 세 장을 넣은 그림(Tailwind CSS 4.3.3으로 컴파일, 2026-12-27 실행)')
b+=IMG(14,'수_14_터미널_브라우저에서_읽은_적용값.png','터미널 화면. python check_theme.py 의 출력. Chromium 158.0.8127.36. 기존: 버튼 배경색 oklch(0.205 0 0), 카드 모서리 10px, 본문 줄 간격 30.4px, 인용문 왼쪽 선 4px, 소제목 이동 여백 80px, 맨 앞의 글꼴 -apple-system. 통째로 덮어씀: 버튼 배경색 oklch(0.618 0.0778 65.5444), 카드 모서리 4px, 본문 줄 간격 24px, 인용문 왼쪽 선 0px, 소제목 이동 여백 0px, 맨 앞의 글꼴 Libre Baskerville. 색 토큰만 병합: 버튼 배경색 oklch(0.618 0.0778 65.5444), 카드 모서리 10px, 본문 줄 간격 30.4px, 인용문 왼쪽 선 4px, 소제목 이동 여백 80px, 맨 앞의 글꼴 -apple-system',S_RUN)
b+=IMG(15,'수_15_도식_덮어쓰면_색_말고도_바뀐다.png','브라우저에서 읽은 적용값을 표로 그린 도식. 버튼 배경색: 기존 무채색, 통째로 덮어씀 갈색, 색 토큰만 병합 갈색. 카드 모서리: 10px, 4px, 10px. 본문 줄 간격: 30.4px, 24px, 30.4px. 인용문 왼쪽 선: 4px, 0px, 4px. 소제목 이동 여백: 80px, 0px, 80px. 맨 앞의 글꼴: -apple-system, Libre Baskerville, -apple-system. 통째로 덮어쓴 쪽은 색 말고도 다섯 가지가 바뀌었다')
b+=TABLE(['확인한 값','기존','통째로 덮어씀','색 토큰만 병합'],[
['버튼 배경색','`oklch(0.205 0 0)`','`oklch(0.618 0.0778 65.5444)`','`oklch(0.618 0.0778 65.5444)`'],
['카드 모서리','10px','**4px**','10px'],
['본문 줄 간격','30.4px','**24px**','30.4px'],
['인용문 왼쪽 선','4px','**0px**','4px'],
['소제목 이동 여백','80px','**0px**','80px'],
['맨 앞의 글꼴','-apple-system','**Libre Baskerville**','-apple-system']])
b+=P('통째로 덮어쓴 쪽은','색만 바뀐 것이 아닙니다.')
b+=P('이 프로젝트에만 있던 규칙 세 개가','**모두 사라졌습니다.**','줄 간격, 인용문의 선, 이동 여백입니다.')
b+=P('모서리와 글꼴도 바뀌었습니다.','내보낸 CSS에 `--radius`와','`--font-sans` 값이 들어 있기 때문입니다.')
b+=P('색 토큰만 병합한 쪽은','**색만 바뀌었습니다.**')
b+=P('인용문의 선은 그대로 4px이고,','색은 새 primary 색을 따라갑니다.','`var(--primary)`로 적어 두었기 때문입니다.')
b+=HR()
b+=H1('7. 가져오기 전에 확인할 것')
b+=P('노트에는 통째로 덮어쓰면','사라질 수 있는 것을 적어 두었습니다.','이번 예제의 결과와 나란히 놓았습니다.')
b+=TABLE(['노트에 적어 둔 것','이번 예제에서 본 것'],[
['Tailwind와 플러그인 import','shadcn/ui 문서의 기본 테마 CSS에는 `@import "shadcn/tailwind.css"` 줄이 있는데, 내보낸 코드에는 없었다'],
['`@theme inline` 연결','내보낸 코드에도 있다. 내 파일에서 따로 더한 연결이 사라지는지는 확인하지 않았다'],
['글 본문 스타일','본문 줄 간격 30.4px에서 24px로'],
['코드 강조 스타일','예제에 없어서 확인하지 않았다'],
['목차 스크롤 여백','소제목 이동 여백 80px에서 0px로'],
['기존 폰트','맨 앞의 글꼴이 -apple-system에서 Libre Baskerville로']])
b+=P('`@import "shadcn/tailwind.css"` 줄이','무슨 일을 하는지는','확인하지 않았습니다. (확인 필요)')
b+=P('노트의 나머지 메모도 옮깁니다.')
b+=BOX('**테마를 바꿀 때의 원칙** (2026년 8월 노트)','변경을 작은 커밋으로 분리하면 문제가 생겼을 때 테마만 쉽게 되돌릴 수 있다','테마 변경은 기능 위험은 비교적 낮지만 시각적 영향 범위는 사이트 전체다','라이트, 다크, 모바일을 모두 확인해야 한다')
b+=P('이번 예제에서는 라이트 모드만 열었습니다.','다크 모드와 좁은 화면은','확인하지 않았습니다.')
b+=P('글꼴이 왜 바뀌는지,','`@theme inline`이 무슨 일을 하는지는','다음 글에서 따로 봅니다.')
b+=HR()
b+=H1('8. 정리')
b+=IMG(16,'수_16_도식_정리.png','정리 카드. 1. tweakcn은 테마를 고르는 편집기다. 결과물은 CSS 변수 묶음. 2. 테마의 색은 :root와 .dark에 있다. 패키지 안이 아니라 내 CSS 파일에 들어간다. 3. 새 프로젝트면 명령 한 줄(npx shadcn@latest add 테마 주소). 4. 이미 만든 프로젝트면 색 토큰만 옮긴다. 통째로 덮어쓰면 내 규칙이 사라진다. 5. 바꾼 뒤에는 브라우저에서 값을 확인한다. 라이트, 다크, 좁은 화면 모두')
b+=P('찾던 사이트는 tweakcn이었습니다.')
b+=P('테마를 고르면 CSS 변수 묶음이 나오고,','그 값은 내 CSS 파일의','`:root`와 `.dark`에 들어갑니다.')
b+=P('새 프로젝트면 명령 한 줄로 충분합니다.','이미 만든 프로젝트면','**색 값만 옮기는 편이 안전했습니다.**')
b+=P('바꾼 뒤에는 눈으로만 보지 말고','브라우저에서 값을 읽어 확인합니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[tweakcn 공식 사이트|https://tweakcn.com/]]')
b+=P('[[tweakcn 테마 편집기|https://tweakcn.com/editor/theme]]')
b+=P('[[shadcn/ui 문서 - Theming|https://ui.shadcn.com/docs/theming]]')
b+=P('[[shadcn/ui 문서 - CLI|https://ui.shadcn.com/docs/cli]]')
b+=P('[[Tailwind CSS 문서 - Dark mode|https://tailwindcss.com/docs/dark-mode]]')
b+=P('#tweakcn #shadcnui #TailwindCSS #테마 #CSS변수 #globalscss #oklch #웹개발 #프론트엔드 #AI활용')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/wed/2026-12-30_수_tweakcn_사용법_테마_가져와_적용하기.html'))
print('ok')
