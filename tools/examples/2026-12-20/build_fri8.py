from lib import *
# 대표 예시: 독서 노트 카드 한 장(책 제목 "달리기 입문서", "오늘은 32쪽까지", 누른 횟수를 세는 "다시 읽기" 버튼). React 19.2.8과 Tailwind CSS 4.3.3으로 직접 만들었고 Next.js와 shadcn CLI는 실행하지 않았다(build.jsx, check_page.py).
T='[AI활용] Next.js vs React vs Tailwind CSS vs shadcn/ui 차이: 네 도구가 맡는 층'
S_RUN='실제로 실행한 출력을 옮겨 그린 터미널 화면(Node.js 22.23.5, React 19.2.8, Tailwind CSS 4.3.3, Chromium 158, 리눅스, 2026-12-20 실행)'
b=''
b+=IMG(1,'금_01_썸네일.png','대표 이미지(썸네일)')
b+=P('개인 블로그를 Next.js로 만들면서','배운 것을 노트에 적어 두었습니다.')
b+=P('노트를 쓴 이유 중 하나가','이것이었습니다.')
b+=Q('Next.js·React·Tailwind·shadcn/ui가','각각 무슨 역할인지 흐릿했던 부분을','정리해두려고.')
b+=P('처음에는 이렇게 이해하고 있었습니다.')
b+=Q('Next.js로 구조를 만들고,','Tailwind CSS로 디자인하고,','shadcn/ui로 공통 부품을 가져오면','웹이 완성된다')
b+=P('큰 방향은 맞지만','정확하지는 않았습니다.','이번에 공식 문서로 하나씩 다시 확인했습니다.')
b+=P('결론부터 적으면,','**==네 도구는 서로 대신하는 선택지가 아니라','맡는 층이 다른 도구입니다.==**')
b+=P('React는 화면을 조각으로 만들고,','Next.js는 그 React 앱을 돌리는 틀입니다.')
b+=P('Tailwind CSS는 CSS를 적는 방법이고,','shadcn/ui는 내 폴더로 가져오는','부품의 소스 코드입니다.')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-20','대상: React 공식 문서(react.dev, 문서 표시 v19.3), Next.js 공식 문서(Latest v16.5.3), Tailwind CSS 공식 문서(v4.3), shadcn/ui 공식 문서','출발점: Claude와 나눈 대화를 정리해 둔 학습 노트(2026년 8월). **노트의 내용은 공식 문서로 다시 확인했습니다**','직접 실행한 것: React 19.2.8과 Tailwind CSS 4.3.3으로 카드 한 장을 만들어 Chromium 158로 열어 본 예제','실행하지 않은 것: **이 글의 예제에서는 Next.js와 shadcn CLI를 실행하지 않았습니다.** 패키지를 새로 설치할 수 없는 환경이어서, 두 가지는 공식 문서의 설명만 옮겼습니다','환경: Node.js 22.23.5, 리눅스','예시: 독서 노트 카드 한 장(책 제목, 읽은 쪽수, 누른 횟수를 세는 버튼)')
b+=HR()
b+=H1('1. 네 도구는 같은 층이 아니다')
b+=IMG(2,'금_02_도식_네_도구는_맡는_층이_다르다.png','네 도구가 맡는 층. 맨 아래는 브라우저가 아는 세 가지인 HTML, CSS, JavaScript(구조, 모양, 동작). 그 위 왼쪽 줄은 화면과 동작으로, React(화면을 컴포넌트라는 조각으로 만드는 라이브러리) 위에 Next.js(React 앱을 돌리는 틀. 주소를 나누고 서버에서 HTML을 만들고 파일을 묶는다)가 올라간다. 오른쪽 줄은 모양으로, Tailwind CSS(CSS를 적는 방법. 클래스 이름을 쓰면 그에 맞는 CSS를 만들어 파일로 낸다)가 있다. 맨 위의 shadcn/ui는 React 컴포넌트를 Tailwind 클래스로 꾸민 부품의 소스 코드로, 패키지로 설치하지 않고 내 폴더로 가져오며 아래 두 줄을 모두 쓴다')
b+=TABLE(['도구','한 줄로 줄이면','공식 문서의 표현 (제가 옮긴 것)'],[
['React','화면을 컴포넌트라는 조각으로 만드는 라이브러리','웹과 네이티브 화면을 위한 라이브러리'],
['Next.js','React 앱을 돌리는 틀','풀스택 웹 애플리케이션을 만드는 React 프레임워크'],
['Tailwind CSS','CSS를 적는 방법','클래스 이름을 찾아 그에 맞는 스타일을 만들고 CSS 파일로 쓴다'],
['shadcn/ui','내 폴더로 가져오는 부품 소스','컴포넌트 모음이자 코드 배포 플랫폼. 컴포넌트 라이브러리가 아니다']])
b+=P('네 가지를 한 줄에 세워 놓고','"무엇을 고를까"로 보면 헷갈립니다.','**층이 다르기 때문입니다.**')
b+=HR()
b+=H1('2. React: 화면을 조각으로 만든다')
b+=IMG(3,'금_03_React문서_React의_정의.png','React 공식 사이트 첫 화면의 두 부분을 이어 붙인 것(영어). 위는 "React, The library for web and native user interfaces", 아래는 "Create user interfaces from components" 제목과 설명. React는 컴포넌트라는 낱낱의 조각으로 사용자 화면을 만들게 해 준다, Thumbnail, LikeButton, Video 같은 컴포넌트를 만들고 이를 합쳐 화면, 페이지, 앱 전체를 만든다는 내용','출처: React 공식 사이트(react.dev), 2026-12-20 캡처. 로고와 버튼 줄은 빼고 두 부분을 이어 붙였습니다')
b+=P('React는 스스로를','"화면을 위한 라이브러리"라고 소개합니다.')
b+=P('화면을 **컴포넌트**라는 조각으로 나누고,','조각을 합쳐 페이지를 만듭니다.')
b+=P('컴포넌트는 함수입니다.','값을 받아서 화면 조각을 돌려줍니다.')
b+=P('React 문서는 새 앱을 만들 때','프레임워크로 시작하기를 권합니다.','그 목록의 첫 번째가 Next.js입니다.')
b+=HR()
b+=H1('3. Next.js: React 앱을 돌리는 틀')
b+=IMG(4,'금_04_Nextjs문서_What_is_Nextjs.png','Next.js 공식 문서 첫 페이지의 "What is Next.js?"(영어). Next.js는 풀스택 웹 애플리케이션을 만들기 위한 React 프레임워크다, 화면은 React 컴포넌트로 만들고 Next.js는 그 밖의 기능과 최적화를 맡는다, 번들러와 컴파일러 같은 아래 단계의 도구도 자동으로 설정해 준다는 내용','출처: Next.js 공식 문서(nextjs.org/docs, v16.5.3), 2026-12-20 캡처')
b+=P('Next.js 문서의 첫 문장이','답을 그대로 줍니다.')
b+=P('**Next.js는 React 프레임워크입니다.**','화면은 React 컴포넌트로 만들고,','Next.js는 그 밖의 일을 맡습니다.')
b+=TABLE(['Next.js가 맡는 일','공식 문서의 설명'],[
['주소 나누기','폴더와 파일로 주소를 정한다'],
['서버에서 그리기','레이아웃과 페이지는 기본이 Server Component다'],
['도구 설정','번들러와 컴파일러 같은 도구를 자동으로 설정한다'],
['동작 연결','JavaScript로 Client Component를 hydrate해 화면이 동작하게 한다']])
b+=IMG(5,'금_05_Nextjs문서_먼저_알아야_할_것.png','Next.js 공식 문서의 "Pre-requisite knowledge"(영어). 문서는 웹 개발에 어느 정도 익숙하다고 가정하며, 시작하기 전에 익숙하면 좋은 것으로 HTML, CSS, JavaScript, React 네 가지를 목록으로 든다','출처: Next.js 공식 문서(nextjs.org/docs), 2026-12-20 캡처')
b+=P('문서는 미리 알아 둘 것으로','HTML, CSS, JavaScript, React를 듭니다.')
b+=P('React는 Next.js와 나란히 놓인 선택지가 아니라','**Next.js 아래에 깔리는 것**입니다.','이 목록이 그 점을 보여 줍니다.')
b+=P('처음 생각의 "Next.js로 구조를 만든다"는','좁은 표현이었습니다.')
b+=P('HTML 구조를 만드는 것은 React 컴포넌트이고,','Next.js는 그 앱 전체를 돌립니다.')
b+=HR()
b+=H1('4. Tailwind CSS: CSS를 적는 방법')
b+=IMG(6,'금_06_Tailwind문서_동작_방식.png','Tailwind CSS 공식 문서 설치 페이지의 첫머리(영어). Tailwind CSS는 모든 HTML 파일, JavaScript 컴포넌트, 그 밖의 템플릿에서 클래스 이름을 찾아 그에 맞는 스타일을 만들고 정적인 CSS 파일로 써서 동작한다, 빠르고 유연하고 믿을 만하며 실행 시점에 하는 일이 없다는 내용','출처: Tailwind CSS 공식 문서(tailwindcss.com/docs, v4.3), 2026-12-20 캡처')
b+=P('Tailwind CSS는 디자인이 아닙니다.','**CSS를 적는 방법입니다.**')
b+=P('`rounded-2xl`, `p-6`처럼','한 가지 일만 하는 클래스 이름을','HTML에 바로 적습니다.')
b+=P('Tailwind는 파일에서 그 이름들을 찾아','해당하는 CSS를 만들고','파일 하나로 내보냅니다.')
b+=P('브라우저가 받는 것은','보통의 CSS 파일입니다.','실행 중에 하는 일은 없다고 문서에 적혀 있습니다.')
b+=TABLE(['같은 모양을 내는 방법','적는 곳','적는 내용'],[
['CSS를 직접 쓰기','CSS 파일','`.card { border-radius: 1rem; padding: 1.5rem; }`'],
['Tailwind CSS','HTML의 class','`rounded-2xl p-6`']])
b+=HR()
b+=H1('5. shadcn/ui: 설치하는 라이브러리가 아니다')
b+=IMG(7,'금_07_shadcn문서_Introduction.png','shadcn/ui 공식 문서의 "Introduction"(영어). shadcn/ui는 잘 디자인되고 접근성을 갖춘 컴포넌트 모음이자 코드 배포 플랫폼이라는 소개 아래에, 굵은 글씨로 이것은 컴포넌트 라이브러리가 아니며 컴포넌트 라이브러리를 만드는 방법이라고 적혀 있다. 보통의 라이브러리는 NPM에서 패키지를 설치하고 컴포넌트를 불러다 쓰는데, 디자인에 맞게 고쳐야 할 때는 감싸거나 스타일을 덮어쓰는 우회가 필요해진다는 설명이 이어진다','출처: shadcn/ui 공식 문서(ui.shadcn.com/docs), 2026-12-20 캡처')
b+=P('shadcn/ui 문서는 굵은 글씨로','이렇게 적어 두었습니다.','"이것은 컴포넌트 라이브러리가 아니다."')
b+=P('보통의 라이브러리는','패키지를 설치하고 불러다 씁니다.','코드는 `node_modules` 안에 있습니다.')
b+=P('shadcn/ui는 **컴포넌트의 소스 코드를','내 프로젝트 폴더 안에 넣어 줍니다.**')
b+=P('버튼을 바꾸고 싶으면','그 버튼 파일을 직접 고치면 됩니다.','문서가 드는 예도 버튼입니다.')
b+=IMG(8,'금_08_shadcn문서_CLI_add.png','shadcn/ui 공식 문서 CLI 페이지의 "add" 항목(영어). add 명령으로 컴포넌트와 의존성을 프로젝트에 더한다는 설명, 명령 예시 pnpm dlx shadcn@latest add [component], 사용법 shadcn add [options] [components...], 설명 줄 add a component to your project, 그리고 overwrite, all, path, dry-run 같은 옵션 목록','출처: shadcn/ui 공식 문서(ui.shadcn.com/docs/cli), 2026-12-20 캡처')
b+=TABLE(['항목','보통의 컴포넌트 라이브러리','shadcn/ui'],[
['가져오는 방법','패키지 설치','CLI의 `add` 명령으로 파일을 더한다'],
['코드가 있는 곳','`node_modules`','내 프로젝트 폴더'],
['고치는 방법','감싸거나 스타일을 덮어쓴다','파일을 직접 고친다'],
['필요한 것','라이브러리마다 다르다','Tailwind CSS. 문서에 컴포넌트가 Tailwind CSS로 꾸며져 있다고 적혀 있다']])
b+=P('`init` 명령에는 바탕으로 쓸','컴포넌트 라이브러리를 고르는 옵션이 있습니다.','(base, radix, aria 가운데 하나)')
b+=P('그 아래에 층이 하나 더 있다는 뜻입니다.','이 글에서는 거기까지 들어가지 않았습니다.')
b+=P('이 CLI는 이번 예제에서 실행하지 않았습니다.','위 내용은 문서의 설명입니다.')
b+=HR()
b+=H1('6. 처음 생각에서 고친 다섯 가지')
b+=IMG(9,'금_09_도식_처음_생각에서_고친_다섯_가지.png','처음 생각에서 고친 다섯 가지. 노트에 적혀 있던 처음 생각은 Next.js로 구조를 만들고 Tailwind CSS로 디자인하고 shadcn/ui로 공통 부품을 가져오면 웹이 완성된다는 것. 1 Next.js는 HTML 자체가 아니라 React 앱 전체를 돌리는 틀이다(확인: Next.js 문서). 2 Tailwind CSS는 디자인 결과가 아니라 CSS를 적는 방법이다(확인: Tailwind CSS 문서). 3 shadcn/ui는 꼭 써야 하는 라이브러리가 아니라 가져다 쓰는 UI 소스 코드와 그 배포 방식이다(확인: shadcn/ui 문서). 4 React는 모든 동적인 사이트에 꼭 필요한 것은 아니다(확인: 직접 실행). 5 하이드레이션은 서버가 먼저 만든 React HTML에 브라우저의 React 동작을 연결하는 일이다(확인: React와 Next.js 문서, 직접 실행)')
b+=TABLE(['노트에 적어 둔 고침','이번에 확인한 방법','결과'],[
['Next.js는 HTML 자체가 아니라 React 기반 앱의 전체 실행 틀이다','Next.js 문서의 첫 문단','맞다. "React 프레임워크"라고 적혀 있다'],
['Tailwind CSS는 디자인 결과가 아니라 CSS를 작성하는 방법이다','Tailwind CSS 문서, 직접 실행','맞다. 클래스 이름을 CSS로 바꿔 파일로 낸다'],
['shadcn/ui는 필수 라이브러리가 아니라 UI 소스코드 모음과 배포 방식이다','shadcn/ui 문서','맞다. 문서도 컴포넌트 라이브러리가 아니라고 한다'],
['React가 모든 동적 웹사이트에 반드시 필요한 것은 아니다','직접 실행','맞다. JavaScript만으로 같은 버튼을 만들었다'],
['하이드레이션은 서버가 먼저 만든 React HTML에 브라우저의 React 동작을 연결할 때 일어난다','Next.js 문서, 직접 실행','맞다. 연결하기 전에는 버튼을 눌러도 그대로였다']])
b+=P('다섯 가지 모두','공식 문서의 설명과 맞았습니다.')
b+=P('넷째와 다섯째는','문서만으로는 와닿지 않아서','직접 돌려 봤습니다.')
b+=HR()
b+=H1('7. 카드 한 장으로 직접 확인하기')
b+=P('독서 노트 카드 한 장을 만듭니다.','책 제목, 읽은 쪽수,','누른 횟수를 세는 버튼이 있습니다.')
b+=P('Next.js 없이','React와 Tailwind CSS만 써서','틀이 하던 일을 손으로 해 봤습니다.')
b+=H2('React 컴포넌트')
b+=CODE('''import { useState } from "react";
import { Button } from "./ui/button.jsx";

// 독서 노트 카드 한 장: 책 제목, 읽은 쪽수, 누른 횟수를 세는 버튼
export function NoteCard({ title, page }) {
  const [count, setCount] = useState(0);
  return (
    <article className="mx-auto max-w-sm rounded-2xl bg-white p-6 shadow-lg">
      <h2 className="text-xl font-bold text-slate-900">{title}</h2>
      <p className="mt-1 text-slate-500">오늘은 {page}쪽까지</p>
      <Button className="mt-4" onClick={() => setCount(count + 1)}>
        다시 읽기 {count}번
      </Button>
    </article>
  );
}''',[('useState','#ffd43b'),('NoteCard','#8ce99a'),('className','#74c0fc'),('import ','#b197fc'),('export ','#b197fc')])
b+=BOX('**줄 단위로 보면** (파일 `components/note-card.jsx`)','`import { useState } from "react"`: 값을 기억하는 기능인 `useState`를 React에서 가져온다','`import { Button } from "./ui/button.jsx"`: 같은 프로젝트의 `components/ui` 폴더에 있는 버튼 부품을 가져온다. 설치한 패키지가 아니라 내 폴더의 파일이다','`export function NoteCard({ title, page })`: 컴포넌트는 함수다. 책 제목과 쪽수를 받는다','`const [count, setCount] = useState(0)`: 누른 횟수를 0에서 시작해 기억한다. `setCount`로 값을 바꾸면 React가 화면을 다시 그린다','`<article className="mx-auto max-w-sm rounded-2xl bg-white p-6 shadow-lg">`: HTML처럼 생긴 이 문법이 JSX다. `className`에 적힌 것이 Tailwind의 클래스 이름이다','`{title}`, `{page}`, `{count}`: 중괄호 안에는 값이 들어간다','`<Button className="mt-4" onClick={() => setCount(count + 1)}>`: 버튼을 누르면 횟수를 하나 올린다')
b+=P('버튼 부품은 `components/ui` 폴더에','제가 직접 쓴 9줄짜리 파일입니다.')
b+=P('제 블로그 프로젝트에서 shadcn/ui 부품이','들어 있던 폴더와 같은 이름입니다.','shadcn/ui의 코드를 가져온 것은 아닙니다.')
b+=H2('HTML로 바꾸고 CSS를 만든다')
b+=CODE('''// 1) React: 컴포넌트를 HTML 글자로 바꾼다
const html = renderToString(<NoteCard title="달리기 입문서" page={32} />);

// 3) Tailwind CSS: 찾은 이름에 해당하는 CSS만 만든다
const compiler = await compile('@import "tailwindcss";', {
  base: process.cwd(),
  loadStylesheet: async (id, base) => {
    const path = require.resolve(id === "tailwindcss" ? "tailwindcss/index.css" : id);
    return { path, base, content: await readFile(path, "utf8") };
  },
});
const baseSize = compiler.build([]).length; // 클래스 이름을 하나도 주지 않았을 때의 기본 CSS
const css = compiler.build([...names]);''',[('renderToString','#ffd43b'),('compile','#ffd43b'),('build','#8ce99a'),('const ','#74c0fc')])
b+=BOX('**줄 단위로 보면** (파일 `build.jsx`의 일부. 전체는 49줄)','`renderToString(<NoteCard ... />)`: React의 서버용 함수다. 컴포넌트를 HTML 글자로 바꿔 돌려준다. React 공식 문서에 있는 함수다','`compile(...)`: Tailwind CSS 패키지 안의 함수다. 평소에는 Tailwind의 CLI나 빌드 도구용 플러그인이 대신 불러 준다. **문서에 사용법이 안내된 함수는 아니어서, 원리를 보려고 직접 불러 본 것이다**','`loadStylesheet`: `@import "tailwindcss"`가 가리키는 CSS 파일을 어디서 읽을지 알려 주는 부분이다','`compiler.build([])`: 클래스 이름을 하나도 주지 않고 만든 CSS다. 기본 스타일만 들어 있다','`compiler.build([...names])`: 소스에서 찾은 클래스 이름 19개를 넘겨 CSS를 만든다')
b+=P('클래스 이름은 정규식으로 찾았습니다.','실제 Tailwind는 자체 스캐너가','이 일을 합니다.')
b+=IMG(10,'금_10_터미널_React로_HTML_Tailwind로_CSS.png','build.jsx를 실행한 터미널 화면. [1] React가 만든 HTML 324자: article, h2, p, button 태그에 클래스 이름이 붙은 HTML 한 줄(화면 폭에 맞춰 다섯 줄로 나눠 적음). [2] 소스에서 찾은 클래스 이름 19개. [3] Tailwind가 만든 CSS 8631자(클래스가 없을 때의 기본 CSS 4614자), .rounded-2xl 규칙이 있는가: 있다, .bg-sky-600 규칙이 있는가: 있다, .bg-red-500 규칙이 있는가: 없다. [4] dist 폴더에 HTML 3개와 style.css를 썼다',S_RUN+'. 324자짜리 HTML 한 줄은 화면 폭에 맞춰 다섯 줄로 나눠 적었습니다')
b+=TABLE(['단계','결과'],[
['React가 만든 HTML','324자'],
['소스에서 찾은 클래스 이름','19개'],
['Tailwind가 만든 CSS','8,631자 (클래스가 없을 때 4,614자)'],
['쓴 클래스 `.rounded-2xl`, `.bg-sky-600`','CSS에 있다'],
['쓰지 않은 클래스 `.bg-red-500`','CSS에 없다']])
b+=P('**쓴 클래스만 CSS에 들어갔습니다.**','쓰지 않은 `bg-red-500`은 없었습니다.')
b+=P('만들어진 CSS의 한 부분은 이렇습니다.')
b+=CODE('''.rounded-2xl {
  border-radius: var(--radius-2xl);
}
.p-6 {
  padding: calc(var(--spacing) * 6);
}''',[('border-radius','#74c0fc'),('padding','#74c0fc')])
b+=P('같은 파일에 `--radius-2xl`은 1rem,','`--spacing`은 0.25rem으로 정해져 있습니다.')
b+=P('클래스 이름이','보통의 CSS 규칙으로 바뀐 것입니다.')
b+=H2('브라우저에서 보기')
b+=IMG(11,'금_11_실제화면_카드_한_장의_세_단계.png','같은 카드가 세 단계를 거치며 달라지는 실제 화면. 1 React가 만든 HTML만: 꾸밈이 없는 제목, 문장, 기본 모양의 버튼. 버튼을 눌러도 글자가 그대로다. 2 Tailwind CSS를 더한 것: 흰 카드에 둥근 모서리와 그림자, 파란 버튼. HTML은 같고 모양만 달라졌으며 버튼을 눌러도 그대로다. 3 동작을 연결한 것: hydrateRoot를 부른 뒤 버튼을 누르니 다시 읽기 0번이 1번이 됐다. 세 화면 모두 만든 파일을 Chromium 158로 열어 찍은 실제 화면이며 Next.js로 만든 화면이 아니다','직접 만든 파일을 Chromium 158로 열어 찍은 실제 화면(2026-12-20 실행)')
b+=IMG(12,'금_12_터미널_버튼을_누르기_전과_뒤.png','터미널 화면 두 개. 첫째는 esbuild로 client.jsx를 파일 하나로 묶은 결과: dist/client.js 190.2kb. 둘째는 check_page.py를 실행한 결과: Chromium 158.0.8127.36. React가 만든 HTML만은 카드 모서리 0px, 누르기 전 다시 읽기 0번, 누른 뒤 다시 읽기 0번. Tailwind CSS를 더한 것은 모서리 16px, 누른 뒤에도 0번. hydrateRoot로 동작을 연결한 것은 모서리 16px, 누른 뒤 1번. React 없이 JavaScript로 만든 것은 모서리 16px, 누른 뒤 1번. 콘솔 오류는 모두 0건',S_RUN)
b+=TABLE(['페이지','카드 모서리','버튼을 누른 뒤'],[
['React가 만든 HTML만','0px','0번 그대로'],
['Tailwind CSS를 더한 것','16px','0번 그대로'],
['`hydrateRoot`로 동작을 연결한 것','16px','1번'],
['React 없이 JavaScript로 만든 것','16px','1번']])
b+=P('둘째 화면까지는','모양만 있고 동작이 없습니다.','버튼을 눌러도 숫자가 그대로였습니다.')
b+=P('셋째 화면에서 브라우저용 JavaScript가','`hydrateRoot`를 부른 뒤에야','버튼이 동작했습니다.')
b+=P('**이것이 하이드레이션입니다.**','서버에서 만든 HTML에','React가 동작을 연결하는 일입니다.')
b+=P('Next.js 문서의 표현으로는,','정적인 HTML에 이벤트 처리기를 붙여','동작하게 만드는 React의 과정입니다.')
b+=P('하이드레이션이 어긋날 때 나는 오류는','예전 글에서 따로 다뤘습니다.')
b+=H2('React 없이도 되는가')
b+=CODE('''let count = 0;
const button = document.getElementById("again");
button.addEventListener("click", () => {
  count += 1;
  button.textContent = `다시 읽기 ${count}번`;
});''',[('addEventListener','#ffd43b'),('getElementById','#ffd43b'),('let ','#74c0fc'),('const ','#74c0fc')])
b+=BOX('**줄 단위로 보면** (파일 `vanilla.html` 안의 script)','`let count = 0`: 누른 횟수를 변수에 둔다','`document.getElementById("again")`: 화면에서 id가 again인 버튼을 찾는다','`button.addEventListener("click", () => {...})`: 버튼을 누를 때 할 일을 정한다','`count += 1`: 횟수를 하나 올린다','`button.textContent = ...`: 버튼의 글자를 직접 바꾼다')
b+=P('React 없이도 같은 동작이 됐습니다.','넷째 고침이 맞았습니다.')
b+=P('차이는 화면을 바꾸는 방식입니다.','여기서는 글자를 직접 바꿨고,','React에서는 값만 바꾸면 화면이 따라 바뀝니다.')
b+=P('브라우저로 보내는 JavaScript의 크기도 달랐습니다.','React를 묶은 파일은 190.2kb였고,','직접 쓴 쪽은 여섯 줄이었습니다.')
b+=P('버튼 하나에는 React가 과합니다.','기억할 값과 화면 조각이 많아질 때','React를 쓸 이유가 생긴다는 것이 제 정리입니다.')
b+=HR()
b+=H1('8. 직접 한 일과 Next.js가 맡는 일')
b+=IMG(13,'금_13_도식_직접_한_일과_Nextjs가_맡는_일.png','직접 한 네 가지와 Next.js가 맡는 네 가지. 1 컴포넌트를 HTML로 바꾸기: 예제에서는 renderToString을 직접 불렀고, Next.js에서는 페이지가 기본으로 서버에서 그려지며 폴더와 파일이 주소가 된다. 2 클래스 이름으로 CSS 만들기: 예제에서는 Tailwind의 compile에 이름 19개를 넘겼고, 평소에는 Tailwind를 빌드 과정에 연결해 두면 빌드할 때 만들어진다. 3 브라우저용 JavaScript 묶기: 예제에서는 esbuild로 파일 하나로 묶었고, Next.js는 번들러와 컴파일러 같은 도구를 자동으로 설정한다. 4 동작 연결하기: 예제에서는 hydrateRoot를 직접 불렀고, Next.js는 JavaScript로 Client Component를 hydrate한다. Next.js는 이 글에서 실행하지 않았다')
b+=P('예제에서 손으로 한 일은 네 가지입니다.')
b+=P('Next.js를 쓰면','이 일들을 주소마다 알아서 해 줍니다.','"틀"이라는 말의 뜻이 이것이었습니다.')
b+=P('그림의 오른쪽 칸은 문서의 설명입니다.','Next.js는 이 글에서 실행하지 않았습니다.')
b+=HR()
b+=H1('9. 무엇을 빼거나 바꿀 수 있나')
b+=IMG(14,'금_14_도식_무엇을_빼거나_바꿀_수_있나.png','무엇을 빼거나 바꿀 수 있나. React 없이 Next.js: 안 된다(Next.js는 React 프레임워크다. 확인: Next.js 문서). Next.js 없이 React: 된다(다른 프레임워크를 쓰거나 처음부터 직접 꾸릴 수 있다. 확인: React 문서). Tailwind CSS 없이 shadcn/ui: 안 된다(부품이 Tailwind CSS로 꾸며져 있어 설치가 필요하다. 확인: shadcn/ui 문서). shadcn/ui 없이 Tailwind CSS: 된다(이 글의 예제는 버튼을 직접 써서 만들었다. 확인: 직접 실행). React 없이 동작하는 버튼: 된다(JavaScript 몇 줄로 같은 동작을 만들었다. 확인: 직접 실행)')
b+=P('층이 다르기 때문에','빼고 넣는 규칙도 서로 다릅니다.')
b+=P('React 없이 Next.js는 쓸 수 없습니다.','Tailwind CSS 없는 shadcn/ui도 그렇습니다.','위층이 아래층에 기대고 있기 때문입니다.')
b+=P('반대 방향은 됩니다.','Next.js 없이 React를 쓸 수 있고,','shadcn/ui 없이 Tailwind CSS만 써도 됩니다.')
b+=HR()
b+=H1('정리')
b+=IMG(15,'금_15_정리카드.png','네 도구를 한 줄씩. React: 화면을 컴포넌트라는 조각으로 만드는 라이브러리로, 컴포넌트는 HTML 글자가 될 수 있고 브라우저에서 동작을 연결할 수 있다. Next.js: React 앱을 돌리는 틀로 주소 나누기, 서버에서 HTML 만들기, 파일 묶기를 맡으며 React 없이는 쓸 수 없다. Tailwind CSS: CSS를 적는 방법으로 쓴 클래스 이름에 해당하는 CSS만 만들며 이름 19개로 8,631자가 나왔다. shadcn/ui: 설치하는 라이브러리가 아니라 내 폴더로 들어오는 부품 소스이며 Tailwind CSS가 있어야 한다')
b+=TABLE(['헷갈렸던 것','확인한 답'],[
['Next.js와 React 중 무엇을 쓰나','고르는 사이가 아니다. Next.js는 React 위에서 돈다'],
['Tailwind CSS는 디자인 도구인가','CSS를 적는 방법이다. 쓴 클래스만 CSS로 만든다'],
['shadcn/ui는 설치하는 라이브러리인가','아니다. 소스 코드를 내 폴더로 가져온다'],
['동작하는 화면에는 React가 꼭 필요한가','아니다. JavaScript만으로도 된다'],
['하이드레이션은 무엇인가','서버가 만든 HTML에 React가 동작을 연결하는 일이다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인(공식 문서): React, Next.js, Tailwind CSS, shadcn/ui의 정의. Next.js의 주소 나누기와 Server Component, hydration 설명. shadcn/ui의 add 명령과 Tailwind CSS가 필요하다는 점','확인(직접 실행): React 19.2.8의 renderToString과 hydrateRoot, Tailwind CSS 4.3.3으로 클래스 이름 19개의 CSS 만들기, Chromium 158에서 버튼을 누르기 전과 뒤. 같은 입력으로 두 번 실행해 출력이 같았다','실행하지 않은 것: Next.js 16과 shadcn CLI. 공식 문서의 설명만 옮겼다','제 정리: 네 도구를 "층"으로 묶은 그림, React를 쓸 이유에 대한 문장','주의: Tailwind의 compile 함수는 문서에 사용법이 안내된 함수가 아니다. 평소에는 CLI나 빌드 도구용 플러그인을 쓴다')
b+=HR()
b+=H1('알게 된 것')
b+=P('**도구 이름이 여러 개 나오면','"무엇을 고르나"보다','"무엇 위에 무엇이 올라가나"를 먼저 봐야 합니다.**')
b+=P('Next.js와 React는 고르는 사이가 아니었고,','Tailwind CSS와 shadcn/ui도 마찬가지였습니다.')
b+=P('틀이 해 주던 일을','한 번 손으로 해 보니','틀이 무엇을 맡는지 보였습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[React 공식 사이트|https://react.dev/]]')
b+=P('[[React 문서 - Creating a React App|https://react.dev/learn/creating-a-react-app]]')
b+=P('[[React 문서 - renderToString|https://react.dev/reference/react-dom/server/renderToString]]')
b+=P('[[Next.js 문서 - What is Next.js?|https://nextjs.org/docs]]')
b+=P('[[Next.js 문서 - Layouts and Pages|https://nextjs.org/docs/app/getting-started/layouts-and-pages]]')
b+=P('[[Next.js 문서 - Server and Client Components|https://nextjs.org/docs/app/getting-started/server-and-client-components]]')
b+=P('[[Tailwind CSS 문서 - Installation|https://tailwindcss.com/docs/installation/using-vite]]')
b+=P('[[Tailwind CSS 문서 - Styling with utility classes|https://tailwindcss.com/docs/styling-with-utility-classes]]')
b+=P('[[shadcn/ui 문서 - Introduction|https://ui.shadcn.com/docs]]')
b+=P('[[shadcn/ui 문서 - CLI|https://ui.shadcn.com/docs/cli]]')
b+=P('[[shadcn/ui 문서 - Manual Installation|https://ui.shadcn.com/docs/installation/manual]]')
b+=P('#Nextjs #React #TailwindCSS #shadcnui #웹개발 #프론트엔드 #하이드레이션 #컴포넌트 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/fri/2026-12-25_금_Nextjs_React_Tailwind_shadcn_차이.html'))
print('ok')
