from lib import *
# 대표 예시: 폴더 reading-notes-toc. 고정 헤더(64px)와 목차 링크 세 개(1장 달리기, 2장 여행, 3장 요리)가 있는 독서 노트 페이지 index.html. 출처의 프로젝트 이름은 쓰지 않는다
T='[AI활용] CSS scroll-margin-top 설정법: 목차 이동 때 제목이 고정 헤더에 가려질 때'
S_MSB='출처: MDN Web Docs "scroll-behavior"(developer.mozilla.org/ko/docs/Web/CSS/Reference/Properties/scroll-behavior), 2026-12-13 캡처'
S_W3C='출처: W3C "CSS Scroll Snap Module Level 1" 5.1절(www.w3.org/TR/css-scroll-snap-1/), 2026-12-13 캡처'
S_PRM='출처: MDN Web Docs "prefers-reduced-motion"(developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion), 2026-12-13 캡처'
S_WH='출처: MDN Web Docs ":where()"(developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:where), 2026-12-13 캡처'
S_RUN='Playwright로 띄운 Chromium 158에서 실제로 실행한 측정 스크립트의 출력을 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
S_SHOT='Chromium 158이 시험용 페이지를 실제로 그린 화면 두 장을 나란히 놓았습니다. 화면 바깥의 제목과 설명 글은 덧붙인 것입니다'
b=''
b+=IMG(1,'목_01_썸네일.png','대표 이미지(썸네일)')
b+=P('블로그 글에 목차를 달던 때의','기록이 노트에 남아 있습니다.')
b+=BOX('**노트에 적힌 요구** (2026-08)','사용자가 원한 것은 전체 마우스 휠에 관성을 넣는 것이 아니라, 목차 링크를 눌렀을 때 해당 제목으로 부드럽게 이동하는 효과다.')
b+=P('그 아래에는','이런 CSS가 적혀 있습니다.')
b+=CODE('''@media (prefers-reduced-motion: no-preference) {
  html {
    scroll-behavior: smooth;
  }
}

.prose :where(h2, h3, h4) {
  scroll-margin-top: 5rem;
}''',[('scroll-behavior: smooth;','#ffd43b'),('scroll-margin-top: 5rem;','#8ce99a')])
b+=P('LLM과 나눈 대화를 정리한 노트라서','"검토 필요" 표시가 붙어 있습니다.')
b+=P('이번에 한 줄씩 공식 문서와 대조하고,','Chromium에서 직접 재 봤습니다.')
b+=P('결론부터 적으면,','**==목차 링크로 이동하면 브라우저는 제목을 화면 맨 위에 맞춥니다. 그 자리에 고정 헤더가 있으면 제목이 가려집니다. `scroll-margin-top`은 제목이 멈추는 자리를 아래로 내리고, `scroll-behavior: smooth`는 그 이동을 부드럽게 만듭니다. `prefers-reduced-motion`으로 감싸 두면 모션 줄이기를 켠 사람에게는 한 번에 이동합니다. 스크롤 라이브러리 없이 CSS 두 묶음으로 됩니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-13','대상: Chromium 158.0.8127.36(Playwright로 실행, 화면 390×640), 고정 헤더 64px와 목차 링크 세 개가 있는 시험용 페이지','근거: MDN Web Docs의 scroll-behavior, scroll-margin-top, scroll-padding-top, prefers-reduced-motion, :where() 문서, W3C의 CSS Scroll Snap Module Level 1, Lenis README, GSAP ScrollSmoother 문서','제 기록: 2026-08 학습 노트에 남은 요구 한 문장과 CSS입니다. 노트에는 "검토 필요" 표시가 붙어 있습니다','실행 화면: 측정 스크립트의 출력을 옮겨 그린 것입니다. 04번 그림 속의 두 화면은 Chromium이 실제로 그린 것입니다','확인하지 않은 것: Safari와 Firefox, 실제 휴대폰, 그때의 블로그 화면(헤더 높이는 기록에 없습니다). 모션 줄이기는 OS 설정이 아니라 Playwright의 흉내 기능으로 확인했습니다','써 보지 않은 것: Lenis와 GSAP는 사용 후기가 아니라 공식 소개만 읽고 적었습니다','예제 이름: 그때의 블로그 대신, 1장 달리기·2장 여행·3장 요리로 나뉜 독서 노트 페이지로 설명합니다')
b+=HR()
b+=H1('1. "부드러운 스크롤"에는 뜻이 둘이다')
b+=IMG(2,'목_02_도식_굴리는_스크롤과_보내는_스크롤.png','"부드러운 스크롤"의 두 가지 뜻. 굴리는 스크롤: 사람이 휠이나 손가락으로 직접 움직인다. 여기에 관성을 넣으려면 페이지의 스크롤 전체를 다루는 라이브러리가 필요하고, scroll-behavior가 바꾸는 대상이 아니다. 보내는 스크롤: 링크나 코드가 정해진 자리로 옮긴다. 목차 링크를 눌렀을 때, 주소에 #이름을 붙여 열었을 때, scrollIntoView()를 불렀을 때이고, scroll-behavior: smooth가 바꾸는 것이다. 노트에 적힌 바람은 뒤쪽이었다')
b+=P('"부드러운 스크롤"이라는 말은','두 가지를 가리킬 수 있습니다.')
b+=TABLE(['종류','누가 움직이나','예'],[
['굴리는 스크롤','사람','휠을 굴린다, 손가락으로 민다'],
['보내는 스크롤','링크나 코드','목차 링크를 누른다, 주소에 `#이름`을 붙여 연다']])
b+=P('노트의 요구는 뒤쪽입니다.','**목차 링크를 눌렀을 때의 이동만','부드러우면 됩니다.**')
b+=P('노트에는 Lenis나 GSAP 같은 라이브러리는','이 요구에는 과하다고 적혀 있습니다.','공식 소개를 찾아 읽어 봤습니다.')
b+=TABLE(['방법','공식 자료의 소개','종류'],[
['Lenis','가볍고 성능 좋은 smooth scroll 라이브러리. WebGL과 스크롤을 맞추거나 패럴랙스를 만드는 데 알맞다고 소개한다 (README)','JavaScript 라이브러리'],
['GSAP ScrollSmoother','ScrollTrigger를 쓰는 페이지에 세로 방향의 smooth-scrolling 효과를 더한다 (공식 문서)','JavaScript 플러그인'],
['CSS `scroll-behavior`','문서 탐색이나 스크롤 API로 스크롤이 일어날 때의 동작을 정한다 (MDN)','브라우저에 들어 있는 CSS 속성']])
b+=P('앞의 두 가지는 써 보지 않았습니다.','위 표는 사용 후기가 아니라','공식 자료를 옮긴 것입니다.')
b+=P('소개만 놓고 보면 앞의 둘은','페이지의 스크롤 전체를 다루는 도구입니다.','이 부분은 소개를 읽은 제 해석입니다.')
b+=HR()
b+=H1('2. scroll-behavior: 가는 방법을 정한다')
b+=IMG(3,'목_03_MDN_scroll-behavior.png','MDN Web Docs 한국어판 "스크롤 동작(scroll-behavior)". scroll-behavior CSS 속성은 문서 탐색 또는 CSSOM 스크롤 API에 의하여 스크롤이 트리거될 때 스크롤을 포함하는 박스의 동작을 설정한다. 사용자에 의해 실행되는 스크롤 등 이 속성에 영향을 받지 않는 다른 스크롤의 종류가 있을 수 있다. 이 속성이 root 요소에 지정되면 뷰포트 전체에 적용된다. 값 auto: 스크롤 박스가 즉시 스크롤된다. 값 smooth: 사용자 에이전트가 정의한 완화 함수를 사용해 부드러운 효과로 스크롤한다',S_MSB)
b+=P('MDN의 설명입니다.','`scroll-behavior`는 문서 탐색이나','스크롤 API로 일어난 스크롤의 동작을 정합니다.')
b+=TABLE(['값','동작'],[
['`auto` (기본값)','즉시 이동한다'],
['`smooth`','브라우저가 정한 완화 함수로 부드럽게 이동한다']])
b+=P('사용자가 직접 하는 스크롤처럼','이 속성의 영향을 받지 않는 스크롤이','있을 수 있다고도 적혀 있습니다.')
b+=P('**1번에서 나눈 두 가지 가운데','"보내는 스크롤"을 다루는 속성입니다.**')
b+=P('root 요소에 지정하면','뷰포트 전체에 적용된다고 합니다.','노트의 CSS가 `html`에 쓴 까닭입니다.')
b+=HR()
b+=H1('3. 그런데 제목이 가려진다')
b+=P('시험용 페이지를 만들었습니다.','화면 위에 고정된 헤더가 있고,','목차 링크가 세 개 있습니다.')
b+=CODE('''<header class="site-header">독서 노트</header>
<main class="prose">
<nav class="toc">
  <a href="#ch1">1장 달리기</a>
  <a href="#ch2">2장 여행</a>
  <a href="#ch3">3장 요리</a>
</nav>
<h2 id="ch1" class="chapter">1장 달리기</h2>
<p>이 문단은 페이지를 길게 만들려고 넣은 독서 노트의 한 줄입니다.</p>''',[('href="#ch2"','#ffd43b'),('id="ch1"','#8ce99a')])
b+=BOX('**줄 단위로 보면** (파일 `index.html`의 앞부분)','1번째 줄 `<header class="site-header">`: 화면 맨 위에 붙어 있는 헤더다. CSS에서 `position: fixed`와 `height: 64px`를 줬다','2번째 줄 `<main class="prose">`: 본문을 감싼다. 노트의 CSS에 나오는 `.prose`가 이것이다','3~7번째 줄 `<nav class="toc">`: 목차다. `<a href="#ch2">`는 같은 페이지 안에서 `id`가 `ch2`인 곳으로 가는 링크다','8번째 줄 `<h2 id="ch1" class="chapter">`: 링크가 도착하는 제목이다. `ch2`와 `ch3`도 같은 모양으로 있다','9번째 줄: 페이지를 길게 만들려고 같은 문단을 장마다 14개씩 넣었다')
b+=P('아무 CSS도 더하지 않고','목차의 "2장 여행"을 눌렀습니다.')
b+=IMG(4,'목_04_Chromium화면_제목이_멈춘_자리.png','목차의 "2장 여행"을 누른 뒤의 화면 두 장. 왼쪽(CSS 없음): 헤더 아래로 본문 문단만 보이고 "2장 여행" 제목은 보이지 않는다. 제목이 0px에 멈춰 높이 64px인 헤더 뒤로 들어갔다. 오른쪽(scroll-margin-top: 5rem): 헤더 바로 아래에 "2장 여행" 제목이 보인다. 제목이 80px에 멈췄다',S_SHOT)
b+=P('왼쪽 화면에는','"2장 여행"이라는 제목이 없습니다.','헤더 뒤에 들어가 있습니다.')
b+=P('재 보니 제목의 위 끝이','화면 위에서 0px 자리에 있었습니다.','헤더는 0px부터 64px까지를 덮고 있습니다.')
b+=P('**브라우저는 제목을','화면 맨 위에 맞췄을 뿐입니다.**','그 자리에 헤더가 있는 것까지는 살피지 않았습니다.')
b+=HR()
b+=H1('4. scroll-margin-top: 멈추는 자리를 정한다')
b+=IMG(5,'목_05_W3C명세_scroll-margin.png','W3C "CSS Scroll Snap Module Level 1" 5.1절 "Scroll Snapping Area: the scroll-margin property"의 일부(영어). 값은 스크롤 스냅 영역을 정하는 바깥쪽 여백이다. 스크롤 스냅 영역은 요소의 테두리 상자를 감싸는 사각형에 그 여백을 더해 정한다. 페이지가 프래그먼트로 이동해 대상 요소가 정해지면, 브라우저는 그 요소의 테두리 상자가 아니라 스크롤 스냅 영역을 써서 화면에 들여올 영역을 정해야 하며, 스냅이 꺼져 있거나 그 요소에 적용되지 않을 때도 그렇다',S_W3C)
b+=P('W3C 명세의 설명입니다.','영어로 되어 있어 제가 옮겨 적습니다.')
b+=P('`scroll-margin`은 요소의','"스크롤 스냅 영역"을','바깥으로 넓히는 값입니다.')
b+=P('스냅은 스크롤이 정해진 자리에','딱 맞춰 멈추게 하는 기능입니다.','이름만 보면 목차와 상관없어 보입니다.')
b+=P('그런데 같은 절의 마지막 문단에','이런 내용이 있습니다.')
b+=P('**프래그먼트로 이동할 때도','브라우저는 이 넓힌 영역을 기준으로','화면에 들여올 자리를 정해야 합니다.**')
b+=P('스냅을 쓰지 않아도 그렇다고 합니다.','프래그먼트는 주소에서','`#` 뒤에 붙는 이름입니다.')
b+=IMG(6,'목_06_도식_scroll-margin-top이_하는_일.png','scroll-margin-top이 하는 일. 값이 0일 때(기본값): 제목 상자의 위 끝을 화면 맨 위에 맞추고, 그 자리에는 64px 높이의 고정 헤더가 있다. scroll-margin-top: 5rem일 때: 제목 위로 80px 넓힌 영역의 위 끝을 화면 맨 위에 맞추므로 제목은 그만큼 아래, 헤더 밑에 멈춘다. 넓힌 영역은 이동할 때만 쓰이고 화면에 그려지는 여백은 생기지 않는다')
b+=P('제목에 `scroll-margin-top: 5rem`을 주고','같은 링크를 다시 눌렀습니다.')
b+=IMG(7,'목_07_터미널_제목이_멈추는_자리.png','measure.py의 출력. CSS 없음: 제목 위치 0px, 헤더 아래 끝 64px, 가려짐. scroll-margin-top: 5rem: 제목 위치 80px, 보임. scroll-padding-top: 5rem: 제목 위치 80px, 보임. 아래 화면: 주소에 #ch2를 붙여 열었을 때와 scrollIntoView()를 불렀을 때도 targetTop이 80이다',S_RUN)
b+=TABLE(['넣은 CSS','제목이 멈춘 자리','결과'],[
['없음','0px','헤더(64px)에 가려졌다'],
['제목에 `scroll-margin-top: 5rem`','80px','헤더 아래에 보였다'],
['`html`에 `scroll-padding-top: 5rem`','80px','헤더 아래에 보였다']])
b+=P('**제목이 80px 자리에 멈췄습니다.**','헤더가 64px이니','16px의 여유가 생긴 셈입니다.')
b+=P('링크를 누르지 않아도 같았습니다.','주소에 `#ch2`를 붙여 열어도,','`scrollIntoView()`를 불러도 80px였습니다.')
b+=P('표의 셋째 줄은 비슷한 속성입니다.','같은 일을 반대쪽에서 합니다.')
b+=TABLE(['속성','어디에 쓰나','하는 일'],[
['`scroll-margin-top`','도착하는 요소 (제목)','그 요소 위쪽으로 영역을 넓힌다'],
['`scroll-padding-top`','스크롤되는 쪽 (여기서는 `html`)','화면 위쪽을 도착 자리에서 뺀다']])
b+=P('MDN은 `scroll-padding-top`을','고정된 툴바에 가려지는 영역을','빼는 데 쓸 수 있다고 설명합니다.')
b+=P('노트는 앞의 것을 골랐습니다.','이 시험에서는 둘의 결과가 같았고,','어느 쪽이 나은지는 가리지 못했습니다.')
b+=HR()
b+=H1('5. 한 번에 가는가, 여러 단계로 가는가')
b+=P('이번에는 가는 방법입니다.','링크를 누른 뒤 1.5초 동안','화면이 그려질 때마다 위치를 적었습니다.')
b+=IMG(8,'목_08_터미널_한_번에_가는가_여러_단계로_가는가.png','스크롤 위치 기록. scroll-behavior가 없을 때: 91프레임 동안 위치가 1가지뿐이고 6ms에 도착. 노트의 CSS 전체: 위치가 34가지였고 564ms에 도착, 0.1초 간격 위치는 0, 160, 785, 998, 1086, 1120, 1124. 같은 CSS에서 모션 줄이기를 켠 것으로 흉내 내면: no-preference 일치가 False가 되고 위치가 다시 1가지, 9ms에 도착. 세 경우 모두 제목 위치는 80px',S_RUN)
b+=TABLE(['조건','거쳐 간 위치의 수','도착까지 걸린 시간'],[
['`scroll-behavior` 없음','1','6ms'],
['노트의 CSS 전체','34','564ms'],
['노트의 CSS 전체 + 모션 줄이기','1','9ms']])
b+=P('`smooth`가 없으면','위치가 한 번에 바뀌었습니다.')
b+=P('`smooth`를 주자 0.56초 동안','서른네 군데를 거쳐 갔습니다.')
b+=P('0.1초마다의 위치를 적으면','0, 160, 785, 998,','1086, 1120, 1124였습니다.')
b+=P('가운데에서 빠르고','끝에서 느려집니다.')
b+=P('`scroll-behavior: smooth`만 넣은 경우도','따로 재 봤습니다.')
b+=P('부드럽게 가기는 했지만','제목은 0px에 멈춰','다시 헤더에 가려졌습니다.')
b+=P('**두 속성은 하는 일이 다릅니다.**','하나는 가는 방법을,','다른 하나는 멈추는 자리를 정합니다.')
b+=HR()
b+=H1('6. prefers-reduced-motion: 켜지 않을 조건')
b+=IMG(9,'목_09_MDN_prefers-reduced-motion.png','MDN Web Docs "prefers-reduced-motion CSS media feature"(영어). 사용자가 기기에서 꼭 필요하지 않은 움직임을 줄이는 설정을 켰는지 알아내는 데 쓰는 미디어 기능이다. 값 no-preference: 사용자가 기기에 선호를 알리지 않았다. 값 reduce: 사용자가 움직임을 줄이는 설정을 켰다',S_PRM)
b+=P('노트의 CSS는 `smooth`를','`@media` 안에 넣어 두었습니다.')
b+=P('MDN의 설명으로는,','사용자가 기기에서 움직임을 줄이는 설정을','켰는지 알아내는 기능입니다.')
b+=TABLE(['값','뜻'],[
['`no-preference`','사용자가 선호를 알리지 않았다'],
['`reduce`','움직임을 줄이는 설정을 켰다']])
b+=P('`no-preference`일 때만','`smooth`가 적용되게 한 것입니다.')
b+=P('5번의 셋째 줄이 그 확인입니다.','설정을 켠 것으로 흉내 내자','이동이 다시 한 번에 일어났습니다.')
b+=P('**멈추는 자리는 그대로 80px였습니다.**','꺼진 것은 움직임뿐입니다.')
b+=P('MDN에는 OS별 설정 위치도 나옵니다.','Windows만 옮기면 이렇습니다.')
b+=TABLE(['OS','MDN에 적힌 설정 위치'],[
['Windows 11','Settings > Accessibility > Visual Effects > Animation Effects'],
['Windows 10','Settings > Ease of Access > Display > Show animations in Windows']])
b+=P('한국어 Windows의 메뉴 이름은','확인하지 못했습니다.','직접 눌러 보지도 않았습니다.')
b+=HR()
b+=H1('7. `:where()`와 `rem`은 왜 썼나')
b+=IMG(10,'목_10_MDN_where.png','MDN Web Docs ":where() CSS pseudo-class"(영어). :where()는 선택자 목록을 인자로 받아 그 가운데 하나에 맞는 요소를 고른다. :is()와의 차이는 :where()의 명시도가 항상 0이라는 점이다',S_WH)
b+=P('`.prose :where(h2, h3, h4)`는','`.prose` 안의 `h2`, `h3`, `h4`를','한꺼번에 고릅니다.')
b+=P('MDN에 따르면 `:where()`는','**명시도가 항상 0입니다.**')
b+=P('명시도는 규칙이 겹쳤을 때','어느 쪽이 이기는지를 정하는 점수입니다.','점수가 같으면 뒤에 쓴 규칙이 이깁니다.')
b+=P('뒤에 규칙을 하나 더 써서','차이를 확인했습니다.')
b+=IMG(11,'목_11_터미널_rem과_where의_효과.png','제목의 scroll-margin-top 계산 값. 기본 상태에서는 80px, html 글자 크기를 20px로 바꾸면 100px. 뒤에 .chapter { scroll-margin-top: 2rem; }을 더 썼을 때: 앞의 규칙이 .prose :where(h2, h3, h4)이면 32px, 앞의 규칙이 .prose h2이면 80px',S_RUN)
b+=TABLE(['앞에 쓴 규칙','뒤에 `.chapter`로 2rem을 줬을 때','계산 값'],[
['`.prose :where(h2, h3, h4)`','뒤의 규칙이 이겼다','32px'],
['`.prose h2`','앞의 규칙이 이겼다','80px']])
b+=P('`:where()`로 써 두면','나중에 특정 제목만 값을 바꾸기가','쉬워집니다.')
b+=P('`5rem`은 `html` 글자 크기의 5배입니다.','글자 크기가 16px일 때 80px였고,','20px로 바꾸자 100px가 됐습니다.')
b+=P('**값은 헤더 높이보다 커야 합니다.**','이 시험에서는 64px보다 큰','80px라서 제목이 보였습니다.')
b+=HR()
b+=H1('8. 노트의 CSS를 한 줄씩')
b+=CODE('''@media (prefers-reduced-motion: no-preference) {
  html {
    scroll-behavior: smooth;
  }
}

.prose :where(h2, h3, h4) {
  scroll-margin-top: 5rem;
}''',[('scroll-behavior: smooth;','#ffd43b'),('scroll-margin-top: 5rem;','#8ce99a')])
b+=BOX('**줄 단위로 보면**','1번째 줄 `@media (prefers-reduced-motion: no-preference) {`: 사용자가 모션 줄이기를 켜지 않았을 때만 안쪽 규칙을 적용한다','2번째 줄 `html {`: 페이지 전체의 스크롤에 적용하려고 root 요소를 고른다','3번째 줄 `scroll-behavior: smooth;`: 링크나 코드로 일어난 스크롤을 부드럽게 이동시킨다','7번째 줄 `.prose :where(h2, h3, h4) {`: 본문 안의 제목들을 고른다. `:where()` 덕분에 나중에 덮어쓰기 쉽다','8번째 줄 `scroll-margin-top: 5rem;`: 그 제목들로 이동할 때 화면 맨 위에서 5rem 아래에 멈추게 한다')
b+=P('기존의 `<a href="#이름">` 링크는','하나도 고치지 않았습니다.','JavaScript도 쓰지 않았습니다.')
b+=HR()
b+=H1('9. 정리')
b+=IMG(12,'목_12_정리카드.png','목차 이동을 다듬을 때 기억할 네 가지. 무엇을 원하는지 먼저 나눈다: 굴리는 스크롤에 관성을 넣는 일과 링크로 보내는 스크롤을 부드럽게 하는 일은 다르다. scroll-margin-top은 멈추는 자리: 고정 헤더보다 큰 값을 주면 제목이 헤더 아래에 멈춘다. scroll-behavior는 가는 방법: smooth를 주면 0.56초 동안 여러 위치를 거쳤다. 모션 줄이기를 존중한다: prefers-reduced-motion: no-preference 안에 넣어 두면 모션 줄이기를 켠 사람에게는 한 번에 이동한다')
b+=TABLE(['노트의 설명','확인 결과','근거'],[
['기존 `<a href="#이름">` 구조를 유지한다','맞다','링크, 주소의 `#`, `scrollIntoView()` 모두 같은 자리에 멈췄다'],
['고정 헤더가 제목을 가리지 않도록 `scroll-margin-top`을 둔다','맞다','W3C 명세 5.1절, 0px에서 80px로 바뀐 측정'],
['모션 줄이기를 켜면 부드러운 효과가 꺼진다','맞다','MDN, 설정을 흉내 낸 측정'],
['전역 스크롤 라이브러리는 이 요구에는 과하다','판단이라 맞고 틀림을 가리지 않았다','목차 이동은 CSS만으로 됐다. 라이브러리는 써 보지 않았다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인(실행): CSS 없이 목차 링크로 이동하면 제목이 0px에 멈춰 64px 헤더에 가려진다. `scroll-margin-top: 5rem`을 주면 80px에 멈춘다. `html`에 `scroll-padding-top: 5rem`을 줘도 80px에 멈춘다','확인(실행): `scroll-behavior: smooth`는 이동을 0.56초 동안 34개 위치로 나눴고, 멈추는 자리는 바꾸지 않았다. 모션 줄이기를 흉내 내면 한 번에 이동했다','확인(실행): `:where()`를 쓴 규칙은 뒤에 쓴 `.chapter` 규칙에 졌고, 쓰지 않은 규칙은 이겼다. 5rem은 글자 크기 16px에서 80px, 20px에서 100px였다','확인(공식 문서): scroll-behavior의 대상과 값, 프래그먼트 이동에 scroll-margin이 쓰인다는 것, prefers-reduced-motion의 값, :where()의 명시도','확인하지 못한 것: Safari와 Firefox, 실제 휴대폰, OS의 모션 줄이기 설정을 직접 켠 경우, 그때 블로그의 헤더 높이','써 보지 않은 것: Lenis, GSAP ScrollSmoother')
b+=HR()
b+=H1('알게 된 것')
b+=P('**"부드러운 스크롤"이라는 말부터','나눠야 했습니다.**','굴리는 것과 보내는 것은 다른 일입니다.')
b+=P('가는 방법과 멈추는 자리도','서로 다른 속성이 맡고 있었습니다.')
b+=P('**`5rem`이라는 숫자는','헤더보다 커야 한다는 조건에서 나옵니다.**','헤더 높이가 바뀌면 같이 봐야 합니다.')
b+=P('모션 줄이기를 존중하는 데는','`@media` 한 줄이면 됐습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[MDN Web Docs - scroll-behavior (한국어)|https://developer.mozilla.org/ko/docs/Web/CSS/Reference/Properties/scroll-behavior]]')
b+=P('[[MDN Web Docs - scroll-margin-top|https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-margin-top]]')
b+=P('[[MDN Web Docs - scroll-padding-top|https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-padding-top]]')
b+=P('[[MDN Web Docs - prefers-reduced-motion|https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion]]')
b+=P('[[MDN Web Docs - :where()|https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:where]]')
b+=P('[[W3C - CSS Scroll Snap Module Level 1|https://www.w3.org/TR/css-scroll-snap-1/]]')
b+=P('[[Lenis - README|https://github.com/darkroomengineering/lenis/blob/main/README.md]]')
b+=P('[[GSAP 문서 - ScrollSmoother|https://gsap.com/docs/v3/Plugins/ScrollSmoother/]]')
b+=P('#CSS #scrollmargintop #scrollbehavior #목차 #고정헤더 #prefersreducedmotion #웹접근성 #프론트엔드 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/thu/2026-12-17_목_CSS_scroll-margin-top_설정법.html'))
print('ok')
