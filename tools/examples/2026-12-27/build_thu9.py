from lib import *
# 대표 예시: 독서 노트 화면의 버튼(bg-primary)과 제목(font-sans). Tailwind CSS 4.3.3에 @theme 연결을 세 가지로 바꿔 넣어 만들어지는 CSS를 비교하고, Chromium에서 .dark 안의 버튼 색과 제목의 글꼴을 읽었다(lab.mjs, check_dark.py, font_lab.mjs, check_font.py).
T='[AI활용] Tailwind CSS v4 @theme inline이란? --primary가 bg-primary가 되는 과정'
S_RUN='실제로 실행한 출력을 옮겨 그린 터미널 화면(Node.js 22.23.5, Tailwind CSS 4.3.3, Python 3.13.18, Chromium 158, 리눅스, 2026-12-27 실행)'
S_TW='출처: Tailwind CSS 공식 문서 Theme variables(tailwindcss.com/docs/theme, v4.3)'
S_SH='출처: shadcn/ui 공식 문서 Theming(ui.shadcn.com/docs/theming)'
b=''
b+=IMG(1,'목_01_썸네일.png','대표 이미지(썸네일)')
b+=P('개인 블로그에 테마를 입히면서','CSS 파일에서 이런 블록을 봤습니다.')
b+=CODE('''@theme inline {
  --color-primary: var(--primary);
}''')
b+=P('그때 노트에는 이렇게 적어 두었습니다.')
b+=Q('CSS 변수와 Tailwind 유틸리티 클래스를','연결하는 번역표다.')
b+=P('번역표라는 말은 맞았습니다.','다만 `inline`이 왜 붙는지는','노트에 적혀 있지 않았습니다.')
b+=P('이번에 공식 문서와 실험으로','그 부분을 확인했습니다.')
b+=P('결론부터 적으면,','**==`@theme`은 변수로 클래스를 만드는 자리이고,','`inline`은 클래스가 내 변수를 바로 가리키게 합니다.==**')
b+=P('`inline`이 없으면','안쪽에서 바꾼 값이 닿지 않을 수 있습니다.','다크 모드 영역에서 직접 확인했습니다.')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-27','대상: Tailwind CSS 공식 문서 Theme variables(문서 표시 v4.3), shadcn/ui 공식 문서 Theming, tweakcn 테마 편집기의 Code 창, MDN의 @layer 문서','출발점: 개인 블로그를 만들며 적어 둔 학습 노트(2026년 8월). **노트의 내용은 공식 문서와 실험으로 다시 확인했고, 노트와 다르게 나온 부분은 본문에 적었습니다**','직접 실행한 것: Tailwind CSS 4.3.3에 작은 CSS를 넣어 컴파일한 결과 비교, 그 결과를 Chromium 158로 열어 읽은 배경색과 글꼴','실행하지 않은 것: **Next.js와 next/font는 실행하지 않았습니다.** 글꼴 변수를 주는 클래스는 직접 적어 흉내 냈습니다','환경: Node.js 22.23.5, Python 3.13.18, 리눅스','예시: 독서 노트 화면의 버튼과 제목')
b+=HR()
b+=H1('1. @theme: 변수로 클래스를 만드는 자리')
b+=IMG(2,'목_02_도식_primary가_bg-primary가_되는_길.png','--primary가 bg-primary가 되는 길을 네 단계로 그린 도식. 1 실제 값: 내가 정한 변수. :root 안의 --primary: oklch(0.618 0.0778 65.5444). 2 번역표: Tailwind의 이름에 잇기. @theme inline 안의 --color-primary: var(--primary). 3 만들어진 CSS: Tailwind가 만든 클래스. .bg-primary의 background-color: var(--primary). 4 쓰는 곳: HTML의 button class="bg-primary". 3번은 Tailwind CSS 4.3.3으로 직접 컴파일해 나온 결과다')
b+=IMG(3,'목_03_Tailwind문서_theme_variables란.png','Tailwind CSS 문서 Theme variables 페이지의 What are theme variables? 항목 앞부분(영어). theme variables는 @theme 지시어로 정의하는 특별한 CSS 변수이며 프로젝트에 어떤 유틸리티 클래스가 있을지에 영향을 준다. 예를 들어 --color-mint-500 같은 theme variable을 정의하면 새 색을 더할 수 있다는 설명과 app.css 예시(@import "tailwindcss", @theme 안에 --color-mint-500: oklch(0.72 0.11 178)), 그러면 bg-mint-500, text-mint-500, fill-mint-500 같은 클래스를 HTML에서 쓸 수 있다는 설명과 HTML 예시',S_TW+', 2026-12-27 캡처')
b+=P('Tailwind 문서는 theme variables를','이렇게 정의합니다.')
b+=P('**`@theme`으로 정의하는 특별한 CSS 변수이고,','프로젝트에 어떤 클래스가 있을지를','정한다.**')
b+=P('문서의 예시는 민트색입니다.','`--color-mint-500`을 정의하면','`bg-mint-500` 같은 클래스가 생깁니다.')
b+=P('보통의 CSS 변수와 다른 점이 여기입니다.','`:root`에 적은 변수는 값만 가집니다.','`@theme`에 적은 변수는 **클래스를 만듭니다.**')
b+=IMG(4,'목_04_Tailwind문서_namespaces.png','Tailwind CSS 문서의 Theme variable namespaces 항목(영어). theme variables는 namespace 안에 정의되고 각 namespace는 하나 이상의 유틸리티 클래스나 variant에 대응한다는 설명과 표. --color-*는 bg-red-500, text-sky-300 같은 색 유틸리티, --font-*는 font-sans 같은 글꼴 유틸리티, --text-*는 text-xl 같은 글자 크기, --font-weight-*는 font-bold, --tracking-*는 tracking-wide, --leading-*는 leading-tight, --breakpoint-*는 sm:* 같은 반응형 variant, --spacing-*는 px-4 같은 간격과 크기, --radius-*는 rounded-sm 같은 모서리 유틸리티',S_TW+', 2026-12-27 캡처')
b+=P('어떤 클래스가 생기는지는','변수 이름의 앞부분이 정합니다.','문서는 이것을 namespace라고 부릅니다.')
b+=TABLE(['이름의 앞부분','생기는 클래스 (문서의 예)'],[
['`--color-*`','`bg-red-500`, `text-sky-300` 같은 색 클래스'],
['`--font-*`','`font-sans` 같은 글꼴 클래스'],
['`--radius-*`','`rounded-sm` 같은 모서리 클래스'],
['`--shadow-*`','`shadow-md` 같은 그림자 클래스']])
b+=P('그래서 `--color-primary`라는 이름이','`bg-primary`라는 클래스가 됩니다.','아래에서 직접 확인했습니다.')
b+=HR()
b+=H1('2. 직접 확인: 연결이 없으면 클래스도 없다')
b+=P('세 가지 CSS를 Tailwind에 넣어','만들어지는 CSS를 비교했습니다.')
b+=CODE('''const TOKENS = `
:root { --primary: oklch(0.618 0.0778 65.5444); }
.dark { --primary: oklch(0.7264 0.0581 66.6967); }
`;
const CASES = [
  ["1_none", "연결 없음", ""],
  ["2_theme", "@theme", "@theme { --color-primary: var(--primary); }"],
  ["3_inline", "@theme inline", "@theme inline { --color-primary: var(--primary); }"],
];''',[('@theme inline {','#ffd43b'),('@theme {','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 `lab.mjs`의 일부. 전체는 51줄)','`TOKENS`: 세 경우에 똑같이 들어가는 실제 값이다. 바깥의 값과 `.dark` 안의 값 두 개다','`CASES`: 파일 이름, 화면에 표시할 이름, 그리고 경우마다 다른 한 줄을 묶었다','첫 번째는 연결이 없다. 두 번째는 `@theme`, 세 번째는 `@theme inline`으로 같은 내용을 적었다','파일의 나머지는 이 CSS를 Tailwind의 `compile` 함수에 넣고, 만들어진 CSS에서 `.bg-primary` 규칙을 찾아 출력한다','`compile`은 Tailwind CSS 패키지 안의 함수다. 평소에는 Tailwind의 CLI나 빌드 도구용 플러그인이 대신 불러 준다. **문서에 사용법이 안내된 함수는 아니어서, 원리를 보려고 직접 불러 본 것이다**')
b+=IMG(5,'목_05_터미널_세_가지_CSS가_만드는_클래스.png','터미널 화면. node lab.mjs 의 출력. 연결 없음: .bg-primary 규칙 없음, --color-primary 선언 없음. @theme: .bg-primary 규칙은 background-color: var(--color-primary), --color-primary 선언은 --color-primary: var(--primary). @theme inline: .bg-primary 규칙은 background-color: var(--primary), --color-primary 선언 없음',S_RUN)
b+=IMG(6,'목_06_도식_연결이_있어야_클래스가_생긴다.png','세 경우를 나란히 놓은 도식. 경우 1 연결 없음: @theme이 없고 만들어진 클래스도 없다. 클래스를 써도 아무 일도 없다. Tailwind가 그 이름을 모른다. 경우 2 @theme: @theme 안에 --color-primary: var(--primary)를 쓰면 .bg-primary의 background-color가 var(--color-primary)가 된다. 클래스는 생기지만 변수를 한 번 거쳐서 간다. 경우 3 @theme inline: 같은 줄을 @theme inline 안에 쓰면 .bg-primary의 background-color가 var(--primary)가 된다. 클래스가 내 변수를 바로 가리킨다')
b+=TABLE(['경우','만들어진 `.bg-primary`','`--color-primary` 선언'],[
['연결 없음','없음','없음'],
['`@theme`','`background-color: var(--color-primary)`','`--color-primary: var(--primary)`'],
['`@theme inline`','`background-color: var(--primary)`','없음']])
b+=P('연결이 없으면','`bg-primary`라는 클래스는','**만들어지지 않습니다.**')
b+=P('HTML에 `bg-primary`를 적어도','아무 일도 일어나지 않습니다.')
b+=P('`@theme`으로 연결하면 클래스가 생깁니다.','이때 클래스는 `--color-primary`를 가리키고,','그 변수가 다시 `--primary`를 가리킵니다.')
b+=P('`inline`을 붙이면 한 단계가 줄어듭니다.','클래스가 `--primary`를 **바로** 가리킵니다.')
b+=HR()
b+=H1('3. inline이 왜 필요한가')
b+=IMG(7,'목_07_Tailwind문서_inline_옵션.png','Tailwind CSS 문서의 Referencing other variables 항목 앞부분(영어). 다른 변수를 참조하는 theme variable을 정의할 때는 inline 옵션을 쓴다는 설명과 app.css 예시(@theme inline 안에 --font-sans: var(--font-inter)). inline 옵션을 쓰면 유틸리티 클래스가 실제 theme variable을 참조하지 않고 그 값을 쓴다는 설명과 dist.css 예시(.font-sans의 font-family: var(--font-inter)). inline을 쓰지 않으면 CSS에서 변수가 풀리는 방식 때문에 기대하지 않은 값이 될 수 있다는 문장',S_TW+', 2026-12-27 캡처')
b+=P('Tailwind 문서는 이렇게 안내합니다.')
b+=P('**다른 변수를 가리키는 theme variable을','정의할 때는 `inline` 옵션을 쓴다.**')
b+=P('`inline`을 쓰면 클래스가','theme variable 자체가 아니라','그 **값**을 쓴다고 합니다.')
b+=IMG(8,'목_08_Tailwind문서_변수가_풀리는_곳.png','Tailwind CSS 문서의 같은 항목 뒷부분(영어). 예를 들어 이 글자는 기대한 Inter가 아니라 sans-serif로 떨어진다는 설명과 HTML 예시: 바깥 div(id parent)의 style에 --font-sans: var(--font-inter, sans-serif), 안쪽 div(id child)의 style에 --font-inter: Inter와 font-family: var(--font-sans). 이렇게 되는 이유는 var(--font-sans)가 --font-sans가 정의된 곳(parent)에서 풀리는데, --font-inter는 더 안쪽(child)에서야 정의되어 그곳에는 값이 없기 때문이라는 설명',S_TW+', 2026-12-27 캡처')
b+=P('이유도 문서에 있습니다.','**변수는 정의된 곳에서','값이 정해지기 때문입니다.**')
b+=P('문서의 예는 이렇습니다.','바깥 요소에서 `--font-sans`를 정의하면서','안쪽에서 정해질 `--font-inter`를 가리킵니다.')
b+=P('바깥에서는 `--font-inter`에 값이 없습니다.','그래서 안쪽 글자는','기대한 글꼴이 아니라 sans-serif가 됩니다.')
b+=IMG(9,'목_09_도식_변수는_정의된_곳에서_정해진다.png','inline이 필요한 이유를 색 토큰으로 그린 도식. 왼쪽 @theme(inline 없음): :root에 --primary 밝은 값과 --color-primary: var(--primary)가 있고, 여기서 밝은 값으로 정해진다. 그 안의 .dark 영역에서 --primary를 어두운 값으로 바꿔도, 버튼 .bg-primary는 var(--color-primary)로 위에서 정해진 값을 물려받아 .dark 안인데도 밝은 값이다. 오른쪽 @theme inline: :root에 --primary 밝은 값, .dark 영역에 --primary 어두운 값이 있고, 버튼은 var(--primary)로 가장 가까운 곳의 값을 직접 읽어 .dark 안에서는 어두운 값이 된다')
b+=P('색 토큰에 옮겨 보면 이렇습니다.')
b+=P('`inline` 없이 연결하면','`--color-primary`는 `:root`에서 정의됩니다.','그 자리의 `--primary`는 밝은 값입니다.')
b+=P('안쪽의 `.dark` 영역에서','`--primary`를 어두운 값으로 바꿔도','이미 정해진 `--color-primary`는 그대로입니다.')
b+=P('(이 문단은 문서의 설명을','색 토큰에 옮겨 본 제 정리입니다.','아래에서 실험으로 확인했습니다)')
b+=HR()
b+=H1('4. 직접 확인: .dark 안의 버튼')
b+=P('같은 버튼을 두 개 놓았습니다.','하나는 바깥에,','하나는 `.dark` 클래스가 붙은 영역 안에 있습니다.')
b+=CODE('''<body class="p-6">
  <button id="outside" class="bg-primary px-4 py-2 rounded-md text-white">바깥의 버튼</button>
  <section class="dark mt-4 flex gap-3">
    <button id="inside" class="bg-primary px-4 py-2 rounded-md text-white">.dark 안의 버튼</button>
  </section>
</body>''',[('class="dark','#ffd43b')])
b+=P('2번에서 만든 CSS 세 가지를','이 HTML에 각각 붙여','브라우저가 계산한 배경색을 읽었습니다.')
b+=IMG(10,'목_10_터미널_dark_안의_버튼_배경색.png','터미널 화면. python check_dark.py 의 출력. Chromium 158.0.8127.36. 연결 없음: 바깥의 버튼 rgba(0, 0, 0, 0), .dark 안의 버튼 rgba(0, 0, 0, 0), html에 .dark를 붙인 뒤 바깥의 버튼 rgba(0, 0, 0, 0). @theme: 바깥의 버튼 oklch(0.618 0.0778 65.5444), .dark 안의 버튼 oklch(0.618 0.0778 65.5444), html에 .dark를 붙인 뒤 바깥의 버튼 oklch(0.7264 0.0581 66.6967). @theme inline: 바깥의 버튼 oklch(0.618 0.0778 65.5444), .dark 안의 버튼 oklch(0.7264 0.0581 66.6967), html에 .dark를 붙인 뒤 바깥의 버튼 oklch(0.7264 0.0581 66.6967)',S_RUN)
b+=IMG(11,'목_11_실제_화면_dark_안의_버튼.png','같은 HTML을 두 가지 CSS로 그린 실제 브라우저 화면. 왼쪽 @theme(inline 없음): 바깥의 버튼과 .dark 안의 버튼 색이 같은 갈색이다. 오른쪽 @theme inline: 바깥의 버튼은 같은 갈색이고 .dark 안의 버튼만 더 밝은 갈색(어두운 모드의 값)이다','Chromium 158이 실제로 그린 화면 두 장을 넣은 그림(Tailwind CSS 4.3.3으로 컴파일, 2026-12-27 실행)')
b+=TABLE(['경우','바깥의 버튼','`.dark` 안의 버튼'],[
['연결 없음','투명','투명'],
['`@theme`','`oklch(0.618 ...)`','**`oklch(0.618 ...)`** 바깥과 같은 값'],
['`@theme inline`','`oklch(0.618 ...)`','**`oklch(0.7264 ...)`** `.dark`의 값']])
b+=P('`inline`이 없으면','`.dark` 안의 버튼도 **바깥과 같은 값**입니다.','안쪽에서 바꾼 값이 닿지 않았습니다.')
b+=P('`inline`을 붙이면','`.dark` 안의 버튼만 `.dark`의 값이 됩니다.')
b+=P('하나 더 확인했습니다.','`.dark`를 문서 맨 위의 `html`에 붙이면','두 경우 모두 `.dark`의 값이 됐습니다.')
b+=P('차이는 `.dark`가','**페이지 안쪽 영역에 붙을 때** 납니다.','화면 일부만 어둡게 하는 경우입니다.')
b+=HR()
b+=H1('5. shadcn/ui와 tweakcn의 코드에서')
b+=IMG(12,'목_12_shadcn문서_Adding_New_Tokens.png','shadcn/ui 문서 Theming 페이지의 Adding New Tokens 항목(영어). 새 토큰을 더하려면 :root와 .dark 아래에 정의한 다음 @theme inline으로 Tailwind에 드러낸다는 설명과 app/globals.css 예시: :root에 --warning과 --warning-foreground, .dark에 같은 이름의 다른 값, @theme inline에 --color-warning: var(--warning)과 --color-warning-foreground: var(--warning-foreground). 이제 컴포넌트에서 bg-warning과 text-warning-foreground를 쓸 수 있다는 문장',S_SH+', 2026-12-27 캡처')
b+=P('shadcn/ui 문서는 새 토큰을 더할 때','이 순서를 안내합니다.')
b+=P('**`:root`와 `.dark`에 값을 정의하고,','`@theme inline`으로 Tailwind에 드러낸다.**')
b+=P('값이 있는 곳과 연결하는 곳이','나뉘어 있습니다.','노트의 "번역표"가 뒤쪽입니다.')
b+=TABLE(['블록','맡는 일','예'],[
['`:root`','라이트 모드의 실제 값','`--primary: oklch(0.618 ...)`'],
['`.dark`','다크 모드의 실제 값','`--primary: oklch(0.7264 ...)`'],
['`@theme inline`','값을 Tailwind의 이름에 잇는다','`--color-primary: var(--primary)`']])
b+=P('테마를 바꿀 때 `:root`와 `.dark`의','값만 바꾸면 되는 이유가 이것입니다.','번역표는 그대로 두면 됩니다.')
b+=IMG(13,'목_13_tweakcn_Code_창의_글꼴_줄.png','tweakcn 테마 편집기의 Code 창에서 index.css 탭을 아래로 내린 화면. @theme inline 블록의 뒷부분으로, --color-chart-4, --color-sidebar 같은 색 연결 줄 아래에 --font-sans: var(--font-sans), --font-mono: var(--font-mono), --font-serif: var(--font-serif) 세 줄이 있고 그 아래에 --radius-sm: calc(var(--radius) - 4px)가 보인다','출처: tweakcn 공식 사이트의 테마 편집기(tweakcn.com/editor/theme), Vintage Paper 테마, 2026-12-27 캡처')
b+=P('tweakcn이 내보낸 코드의','`@theme inline`에는 글꼴 줄도 있습니다.')
b+=CODE('''--font-sans: var(--font-sans);
--font-mono: var(--font-mono);
--font-serif: var(--font-serif);''')
b+=P('색 줄과 다른 점이 있습니다.','**왼쪽과 오른쪽의 이름이 같습니다.**')
b+=P('노트에는 이런 주의가 적혀 있었습니다.')
b+=BOX('**글꼴 변수에 대해 적어 둔 것** (2026년 8월 노트)','`--font-sans: var(--font-sans)`처럼 변수가 자기 자신을 참조하면 실제 폰트가 적용되지 않고 브라우저 기본 폰트로 돌아갈 수 있다','레이아웃에서 제공하는 `--font-geist-sans` 같은 실제 원본 변수를 연결해야 한다')
b+=P('그런데 tweakcn의 코드에는','바로 그 꼴이 들어 있습니다.','어떤 때 문제가 되는지 실험했습니다.')
b+=HR()
b+=H1('6. 직접 확인: 같은 이름을 가리키는 글꼴 줄')
b+=P('글꼴 줄을 세 가지로 바꿔','컴파일하고 브라우저로 열었습니다.')
b+=TABLE(['경우','글꼴 값이 있는 곳','`@theme inline`에 적은 줄'],[
['1','`:root`의 `--font-sans`','`--font-sans: var(--font-sans)`'],
['2','다른 이름인 `--font-lora`','`--font-sans: var(--font-sans)`'],
['3','다른 이름인 `--font-lora`','`--font-sans: var(--font-lora)`']])
b+=P('경우 1은 tweakcn이 내보낸 꼴입니다.','경우 2는 노트에 적은 상황입니다.','글꼴 값이 다른 이름의 변수로 들어옵니다.')
b+=P('Next.js에서는 `next/font`가','글꼴 변수를 주는 클래스를 만들어 줍니다.','여기서는 그 클래스를 직접 적었습니다.')
b+=CODE('''// 글꼴 변수를 주는 클래스. Next.js의 next/font가 만들어 주는 클래스를 흉내 낸 것이다
const FONT_CLASS = ".font-vars { --font-lora: Lora, serif; }";''')
b+=IMG(14,'목_14_터미널_글꼴_줄_세_가지.png','터미널 화면 두 개. 첫째는 node font_lab.mjs 의 출력. :root에 값이 있고 자기 이름으로 연결: .font-sans 규칙은 font-family: var(--font-sans), --font-sans 선언은 --font-sans: var(--font-sans)와 --font-sans: Lora, serif 두 개. 값은 다른 이름에 있는데 자기 이름으로 연결: .font-sans 규칙은 font-family: var(--font-sans), --font-sans 선언은 --font-sans: var(--font-sans) 하나뿐. 값이 있는 원본 변수로 연결: .font-sans 규칙은 font-family: var(--font-lora), --font-sans 선언 없음. 둘째는 python check_font.py 의 출력. 첫 경우: 제목에서 본 --font-sans 값 Lora, serif, 실제로 쓰인 글꼴 Lora. 둘째 경우: --font-sans 값 없음, 계산된 font-family의 맨 앞 -apple-system, 실제로 쓰인 글꼴 Inter. 셋째 경우: 계산된 font-family의 맨 앞 Lora, 실제로 쓰인 글꼴 Lora',S_RUN)
b+=IMG(15,'목_15_실제_화면_글꼴_세_경우.png','글꼴 줄 세 경우를 실제 브라우저 화면과 함께 놓은 그림. 경우 1 :root에 값이 있다: :root에 --font-sans: Lora, serif가 있고 @theme inline에 --font-sans: var(--font-sans). 제목 Reading Notes가 세리프 글꼴 Lora로 그려졌다. 경우 2 값은 다른 이름에 있다: .font-vars 클래스에 --font-lora: Lora, serif가 있고 @theme inline에 --font-sans: var(--font-sans). 제목이 Lora가 아니라 산세리프 글꼴 Inter로 그려졌다. 경우 3 값이 있는 변수를 가리킨다: @theme inline에 --font-sans: var(--font-lora). 제목이 Lora로 그려졌다','Chromium 158이 실제로 그린 화면 세 장을 넣은 그림(Tailwind CSS 4.3.3으로 컴파일, 2026-12-27 실행)')
b+=TABLE(['경우','제목에서 본 `--font-sans` 값','실제로 쓰인 글꼴'],[
['1. `:root`에 값이 있다','`Lora, serif`','Lora'],
['2. 값은 다른 이름에 있다','**값 없음**','**Inter** (Lora가 아니다)'],
['3. 값이 있는 변수를 가리킨다','값 없음','Lora']])
b+=P('경우 2에서 글꼴이 적용되지 않았습니다.')
b+=P('`--font-sans`는 자기 자신을 가리킬 뿐,','어디에도 실제 값이 없습니다.','브라우저에서 읽은 값도 비어 있었습니다.')
b+=P('제목은 Lora 대신','Tailwind가 기본으로 넣어 둔','글꼴 묶음으로 그려졌습니다.')
b+=P('**노트와 다른 점이 하나 있습니다.**','노트에는 브라우저 기본 폰트로','돌아간다고 적었습니다.')
b+=P('이번 실험에서 쓰인 것은','Tailwind의 기본 글꼴 묶음이었습니다.','이 환경에서는 그것이 Inter였습니다.')
b+=P('경우 1은 왜 괜찮을까요.')
b+=P('만들어진 CSS를 보면 Tailwind는','`--font-sans: var(--font-sans)`를','`theme`이라는 레이어 안에 적습니다.')
b+=P('제가 `:root`에 적은','`--font-sans: Lora, serif`는','레이어 밖에 있습니다.')
b+=P('MDN 문서에 따르면','레이어 밖의 스타일은','레이어 안의 스타일을 항상 이깁니다.')
b+=P('그래서 브라우저가 읽은 값은','`Lora, serif`였습니다.','tweakcn의 코드가 동작하는 이유입니다.')
b+=P('(만들어진 CSS와 MDN의 설명을','이어 본 제 해석입니다)')
b+=P('경우 3은 Tailwind 문서의 예시와','같은 꼴입니다.','오른쪽에 **값이 있는 변수의 이름**을 적습니다.')
b+=IMG(16,'목_16_도식_왼쪽_이름과_오른쪽_이름.png','@theme inline의 한 줄을 읽는 법을 세 칸으로 그린 도식. 이름이 서로 다르다: --color-primary: var(--primary). 왼쪽은 Tailwind가 정한 이름이고 오른쪽은 내 변수여서 헷갈릴 일이 없다. 색 토큰이 이 꼴이다. 이름이 같다: --font-sans: var(--font-sans). --font-sans라는 이름에 실제 값이 따로 있어야 하고, 없으면 자기 자신을 가리킬 뿐이다. 값이 어디 있는지 확인한다. 값이 있는 원본을 가리킨다: --font-sans: var(--font-lora). 글꼴 값을 가진 변수의 이름을 오른쪽에 적는다. Tailwind 문서의 예시도 이 꼴이며 권하는 꼴이다. tweakcn이 내보낸 코드는 가운데 꼴이고 같은 코드의 :root에 --font-sans 값이 함께 들어 있어서 동작한다')
b+=P('앞의 글에서 색 토큰만 옮긴 이유가','여기서 하나 더 생깁니다.')
b+=P('내보낸 코드의 `@theme inline`을','통째로 가져오면 글꼴 줄도 따라옵니다.')
b+=P('내 프로젝트의 글꼴 변수 이름이 다르고','`:root`의 글꼴 값을 함께 가져오지 않으면','경우 2가 됩니다.')
b+=HR()
b+=H1('7. 정리')
b+=IMG(17,'목_17_도식_정리.png','정리 카드. 1. @theme은 변수로 클래스를 만드는 자리다. --color-primary가 있어야 bg-primary가 생긴다. 2. 실제 색 값은 :root와 .dark에 둔다. @theme inline은 그 값을 가리키기만 한다. 3. inline을 쓰면 클래스가 내 변수를 바로 가리킨다(var(--primary)). 4. inline이 없으면 변수가 :root에서 정해져 버린다. 안쪽 .dark의 값이 닿지 않는다. 5. 오른쪽에는 값이 실제로 있는 변수를 적는다. 같은 이름을 가리킬 때는 값이 있는지 확인한다')
b+=P('`@theme inline`은 번역표가 맞았습니다.')
b+=P('왼쪽에는 Tailwind가 알아보는 이름을,','오른쪽에는 값이 있는 내 변수를 적습니다.')
b+=P('`inline`은 클래스가','내 변수를 바로 가리키게 합니다.','안쪽에서 바꾼 값이 닿게 하려는 것입니다.')
b+=P('그리고 오른쪽에 적은 변수에','**실제 값이 있는지** 확인합니다.','이름이 같을 때 특히 그렇습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Tailwind CSS 문서 - Theme variables|https://tailwindcss.com/docs/theme]]')
b+=P('[[shadcn/ui 문서 - Theming|https://ui.shadcn.com/docs/theming]]')
b+=P('[[tweakcn 테마 편집기|https://tweakcn.com/editor/theme]]')
b+=P('[[MDN - @layer|https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@layer]]')
b+=P('#TailwindCSS #themeinline #CSS변수 #shadcnui #tweakcn #다크모드 #웹폰트 #웹개발 #프론트엔드 #AI활용')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/thu/2026-12-31_목_Tailwind_theme_inline이란.html'))
print('ok')
