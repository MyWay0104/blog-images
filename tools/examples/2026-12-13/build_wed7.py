from lib import *
# 대표 예시: 폴더 reading-notes-md. 독서 노트 문단 두 줄 아래에 구분선을 붙여 쓴 note_stuck.md 와, 구분선 줄만 바꾼 파일들. 출처의 프로젝트 이름은 쓰지 않고 "Notion에 저장한 글을 다시 읽어 오는 블로그"로만 적는다
T='[AI활용] Markdown 구분선 --- 오류 해결: 문단이 제목으로 바뀌는 이유 (Setext 제목)'
S_CM='출처: CommonMark 명세 0.31.2(spec.commonmark.org/0.31.2/), 2026-12-13 캡처'
S_DG='CommonMark 사이트의 시험 도구 dingus(spec.commonmark.org/dingus/)에 예제를 넣은 실제 화면, 2026-12-13 캡처'
S_NV1='출처: Notion 개발자 문서 "Enhanced markdown format (v1, deprecated)"(developers.notion.com/guides/data-apis/enhanced-markdown), 2026-12-13 캡처'
S_NMG='출처: Notion 개발자 문서 "Migrate to Notion-flavored Markdown (v2)"(developers.notion.com/guides/data-apis/migrate-to-notion-flavored-markdown), 2026-12-13 캡처'
S_RUN='리눅스 환경에서 실제로 실행한 명령과 출력을 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
b=''
b+=IMG(1,'수_01_썸네일.png','대표 이미지(썸네일)')
b+=P('Notion에 저장한 글을 다시 읽어 와서','웹 화면으로 보여 주는 블로그를','만들던 때의 기록입니다.')
b+=BOX('**노트에 "실제로 확인된 문제"로 남은 줄** (2026-08)','블록 사이 빈 줄이 사라짐','구분선 `---`가 앞 문단에 붙음','Markdown 해석상 앞 문단 전체가 제목으로 바뀜','긴 제목 때문에 모바일 가로 스크롤 발생')
b+=P('구분선 하나가 왜','문단을 제목으로 바꾸는지는','노트에 적혀 있지 않았습니다.')
b+=P('이번에 Markdown 명세를 읽고','변환기 여덟 가지로 직접 돌려 봤습니다.')
b+=P('결론부터 적으면,','**==문단 바로 아래에 `---`를 붙여 쓰면, Markdown은 그것을 구분선이 아니라 제목에 긋는 밑줄로 읽습니다. Setext 제목이라는 문법입니다. 그래서 윗문단 전체가 `<h2>` 제목이 됩니다. 구분선 앞뒤에 빈 줄을 두면 해결됩니다. 블록 사이를 줄바꿈 한 번으로 잇는 형식에서 받아 온 글이라면, 변환하기 전에 빈 줄을 넣어 줘야 합니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-13','대상: CommonMark 명세 0.31.2, GFM 명세 0.29-gfm, 변환기 여덟 가지(markdown-it-py 4.2.0, marko 2.1.2, mistune 3.4.0, marked 18.0.10, pandoc 3.1.3의 commonmark·gfm·markdown 형식, Python-Markdown 3.11), markdownlint-cli 0.49.0, Chromium 158','근거: CommonMark 명세 4.1·4.2·4.3, GFM 명세, Notion 개발자 문서 세 쪽, markdownlint 규칙 문서, Python-Markdown 문서, Pandoc 매뉴얼, Daring Fireball의 Markdown 문법 문서','제 기록: 2026-08 학습 노트에 남은 위의 네 줄입니다. 노트에는 "검토 필요" 표시가 붙어 있습니다','실행 화면: 리눅스 환경에서 실제로 실행한 명령과 출력을 옮겨 그린 것입니다. dingus 화면 두 장은 실제 화면 캡처입니다','확인하지 않은 것: Notion API 호출(문서만 읽었습니다), 그때 쓴 변환기와 화면의 CSS','예제 이름: 그때의 글 대신, 독서 노트 두 줄 아래에 구분선을 쓴 `note_stuck.md`로 설명합니다')
b+=HR()
b+=H1('1. 구분선을 그었는데 제목이 생겼다')
b+=IMG(2,'수_02_도식_빈_줄_하나의_차이.png','빈 줄 하나의 차이. 왼쪽: 문단 두 줄 바로 아래에 하이픈 세 개를 붙여 쓰면, 보이는 것은 두 줄이 합쳐진 큰 제목(h2)과 다음 문단(p)이다. 오른쪽: 하이픈 세 개의 앞뒤에 빈 줄을 두면 문단(p), 구분선(hr), 문단(p)으로 보인다. 하이픈 세 개는 구분선이기도 하고 제목에 긋는 밑줄이기도 하며, 바로 윗줄에 글이 있으면 밑줄로 읽힌다')
b+=P('독서 노트 두 줄을 쓰고,','그 아래에 구분선을 그었습니다.')
b+=CODE('''달리기를 다룬 에세이를 읽었다.
매일 조금씩 달리는 이야기가 좋았다.
---
다음에는 소설을 읽을 예정이다.''',[('---','#ffd43b')])
b+=P('이 네 줄을 CommonMark 사이트의','시험 도구(dingus)에 넣었습니다.')
b+=IMG(3,'수_03_dingus_붙여_쓴_경우.png','commonmark.js dingus 화면. 입력 칸에 독서 노트 두 줄, 하이픈 세 개, 다음 문단 한 줄을 넣자, Preview에 "달리기를 다룬 에세이를 읽었다. 매일 조금씩 달리는 이야기가 좋았다."가 큰 제목으로 나오고 그 아래에 "다음에는 소설을 읽을 예정이다."가 작은 글씨로 나온다. 구분선은 보이지 않는다',S_DG)
b+=P('**구분선은 보이지 않고,','윗문단 두 줄이 큰 제목이 됐습니다.**')
b+=P('HTML 탭에는 이렇게 나왔습니다.')
b+=CODE('''<h2>달리기를 다룬 에세이를 읽었다.
매일 조금씩 달리는 이야기가 좋았다.</h2>
<p>다음에는 소설을 읽을 예정이다.</p>''',[('<h2>','#ff8787'),('</h2>','#ff8787')])
b+=P('같은 HTML을 Chromium에서','375px 폭으로 열어','글자 크기를 재 봤습니다.')
b+=TABLE(['쓴 방법','첫 요소','글자 크기','굵기'],[
['문단 바로 아래에 `---`','`<h2>`','24px','700'],
['앞뒤에 빈 줄을 둔 `---`','`<p>`','16px','400']])
b+=P('브라우저 기본 스타일에서 잰 값입니다.','문단이 제목이 되면서','글자가 커지고 굵어졌습니다.')
b+=HR()
b+=H1('2. `---`에는 뜻이 둘이다')
b+=IMG(4,'수_04_CommonMark명세_구분선과_제목이_겹칠_때.png','CommonMark 명세 4.1 Thematic breaks의 일부(영어). Example 58: Foo, 별표 세 개, bar는 문단, 구분선(hr), 문단이 된다. 이어지는 설명: 구분선 조건에 맞는 하이픈 줄이 setext 제목의 밑줄로도 읽힐 수 있으면 setext 제목으로 읽는 쪽이 우선한다. Example 59: Foo, 하이픈 세 개, bar는 h2 제목 Foo와 문단 bar가 된다',S_CM)
b+=P('CommonMark 명세 4.1의 한 부분입니다.','영어로 되어 있어 제가 옮겨 적습니다.')
b+=P('별표 세 개는 문단을 끊고','구분선이 됩니다. (Example 58)')
b+=P('하이픈 세 개는 다릅니다.','구분선도 되고 제목의 밑줄도 될 수 있으면','**제목으로 읽는 쪽이 우선합니다.** (Example 59)')
b+=IMG(5,'수_05_CommonMark명세_Setext_제목.png','CommonMark 명세 4.3 Setext headings의 일부(영어). setext 제목은 빈 줄로 끊기지 않은 한 줄 이상의 글과 그 뒤의 밑줄로 이뤄진다. 밑줄은 등호만 이어진 줄이거나 하이픈만 이어진 줄이다. 등호면 1단계, 하이픈이면 2단계 제목이다. 아래 조각: 문단과 그 뒤의 setext 제목 사이에는 빈 줄이 필요하고, 그렇지 않으면 문단이 제목 내용의 일부가 된다. Example 95: Foo, Bar, 하이픈 세 개는 h2 제목 "Foo Bar"가 된다',S_CM)
b+=P('그 제목이 Setext 제목입니다.','글 아래에 밑줄을 그어','제목을 만드는 문법입니다.')
b+=TABLE(['이름','쓰는 법','만들 수 있는 제목'],[
['ATX 제목','줄 앞에 `#`을 1~6개 쓴다','1~6단계'],
['Setext 제목','글 아래에 `{==}=`나 `---`를 긋는다','1단계(`=`), 2단계(`-`)']])
b+=P('정의에서 눈여겨볼 곳은','"한 줄 이상의 글"입니다.')
b+=P('**빈 줄 없이 이어진 여러 줄이','통째로 제목 안에 들어갑니다.**','Example 95가 바로 그 경우입니다.')
b+=P('명세는 이렇게 덧붙입니다.','문단과 그 뒤의 Setext 제목 사이에는','빈 줄이 필요하다는 것입니다.')
b+=P('빈 줄이 없으면','문단이 제목의 일부가 된다고','적혀 있습니다.')
b+=P('Markdown을 만든 John Gruber의','문법 문서에도 이 방식이 나옵니다.','밑줄의 글자 수는 몇 개든 된다고 합니다.')
b+=HR()
b+=H1('3. 변환기 여섯 개의 결과')
b+=P('명세대로 되는지','변환기로 돌려 봤습니다.')
b+=IMG(6,'수_06_터미널_변환기_여섯_개의_결과.png','note_stuck.md의 내용(문단 두 줄, 하이픈 세 개, 문단 한 줄)과, 그것을 변환한 결과. markdown-it-py는 윗문단 두 줄을 h2로, 마지막 줄을 p로 만들었다. marko, mistune, marked도 같은 세 줄을 냈고, pandoc의 commonmark와 gfm 형식도 h2와 p를 냈다',S_RUN)
b+=TABLE(['변환기','버전','윗문단 두 줄'],[
['markdown-it-py','4.2.0','`<h2>`'],
['marko','2.1.2','`<h2>`'],
['mistune','3.4.0','`<h2>`'],
['marked','18.0.10','`<h2>`'],
['pandoc (commonmark 형식)','3.1.3','`<h2>`'],
['pandoc (gfm 형식)','3.1.3','`<h2>`']])
b+=P('여섯 개가 모두','윗문단 두 줄을 제목으로 만들었습니다.')
b+=P('**노트의 "앞 문단 전체가 제목으로 바뀜"은','명세에 적힌 그대로의 동작이었습니다.**','변환기의 오류가 아닙니다.')
b+=P('GitHub이 쓰는 GFM 명세에도','같은 문장과 같은 예제가 있습니다.')
b+=HR()
b+=H1('4. 모든 변환기가 그렇지는 않다')
b+=IMG(7,'수_07_CommonMark명세_네_가지_해석.png','CommonMark 명세 4.3의 호환성 노트(영어). 기존 Markdown 구현 대부분은 setext 제목의 글이 여러 줄에 걸치는 것을 허용하지 않는다. Foo, bar, 하이픈 세 개, baz 네 줄을 읽는 방법에는 합의가 없고 네 가지 해석이 있다. 1: 문단 Foo, 제목 bar, 문단 baz. 2: 문단 Foo bar, 구분선, 문단 baz. 3: 문단 Foo bar — baz. 4: 제목 Foo bar, 문단 baz. 명세는 4번이 가장 자연스럽다고 본다. 2번을 원하면 구분선 앞뒤에 빈 줄을 둔다(Example 104)',S_CM)
b+=P('명세에는 호환성 노트가 붙어 있습니다.','예전 구현들은 이 네 줄을','서로 다르게 읽었다는 내용입니다.')
b+=P('해석은 네 가지로 갈렸고,','CommonMark는 4번을 골랐습니다.','문단 전체가 제목이 되는 쪽입니다.')
b+=P('남은 두 변환기로도 돌려 봤습니다.')
b+=IMG(8,'수_08_터미널_다르게_읽는_변환기_둘.png','같은 note_stuck.md를 다르게 읽는 변환기 둘. Python-Markdown은 문단(p), 구분선(hr), 문단(p)으로 만들었다. pandoc의 markdown 형식은 세 줄을 문단 하나로 합쳤고 하이픈 세 개는 긴 줄표 글자가 됐다. 아래 화면: 윗문단이 한 줄뿐인 note_single.md에서는 두 변환기 모두 그 한 줄을 h2로 만들었다',S_RUN)
b+=TABLE(['명세가 든 해석','결과','제 실행에서 이렇게 읽은 변환기'],[
['1','문단, 제목(바로 윗줄만), 문단','없었다'],
['2','문단, 구분선, 문단','Python-Markdown'],
['3','문단 하나 (`---`가 글자로 남는다)','pandoc의 markdown 형식'],
['4','제목(두 줄 전체), 문단','markdown-it-py, marko, mistune, marked, pandoc의 commonmark·gfm 형식']])
b+=P('Python-Markdown 문서는','John Gruber의 Markdown을','구현한 것이라고 스스로를 소개합니다.')
b+=P('Pandoc 매뉴얼에는','자체 Markdown 형식에서는 제목 앞에','빈 줄이 필요하다고 적혀 있습니다.')
b+=P('두 변환기가 다르게 읽은 까닭은','거기에 있는 것으로 보입니다.','이 부분은 제 추론입니다.')
b+=P('윗문단이 한 줄일 때는 달랐습니다.','**여덟 개 모두 그 한 줄을','제목으로 만들었습니다.**')
b+=P('같은 글이라도 변환기에 따라','다르게 보일 수 있습니다.','쓰는 곳과 보여 주는 곳이 다르면 더 그렇습니다.')
b+=HR()
b+=H1('5. 구분선은 왜 문단에 붙었나')
b+=P('노트의 앞 두 줄로 돌아갑니다.','빈 줄이 사라졌고,','구분선이 앞 문단에 붙었다는 기록입니다.')
b+=IMG(9,'수_09_Notion문서_v1의_구분선과_빈_줄.png','Notion 개발자 문서 "Enhanced markdown format (v1, deprecated)"의 Divider와 Empty line 항목(영어). Divider는 하이픈 세 개로 적는다. Empty line은 empty-block 태그로 적고, 그 태그는 한 줄을 차지해야 하며, 그냥 비워 둔 줄은 지워진다',S_NV1)
b+=P('Notion 개발자 문서에서 찾았습니다.','v1이라고 부르는 형식의 설명입니다.')
b+=P('구분선은 `---`로 적습니다.','빈 줄을 남기려면 따로 태그를 써야 하고,','**그냥 비워 둔 줄은 지워집니다.**')
b+=IMG(10,'수_10_Notion문서_v1과_v2의_블록_사이.png','Notion 개발자 문서 "Migrate to Notion-flavored Markdown (v2)"의 Syntax differences(영어). 각 줄은 같은 내용을 두 버전으로 보인 것이고 실제 API 출력에서 가져왔다고 적혀 있다. Structure 표의 Between blocks 줄: v1은 One newline, v2는 One blank line. v2에서는 줄바꿈 한 번으로 나뉜 줄들이 한 블록으로 합쳐진다. Empty block 줄: v1은 empty-block 태그, v2는 p 태그',S_NMG)
b+=P('v1에서 v2로 옮기는 안내에는','두 형식을 견준 표가 있습니다.','실제 API 출력에서 가져온 것이라고 합니다.')
b+=TABLE(['','v1 (enhanced markdown)','v2 (Notion-flavored Markdown)'],[
['블록과 블록 사이','줄바꿈 한 번','빈 줄 하나'],
['기본값인 Notion-Version','2026-03-11까지','2026-12-01부터']])
b+=P('**v1에서는 블록 사이가','줄바꿈 한 번입니다.**')
b+=P('문단 블록 다음에 구분선 블록이 오면','문단 바로 아랫줄에 `---`가 옵니다.','노트에 남은 두 줄과 맞습니다.')
b+=IMG(11,'수_11_도식_두_규칙이_만나는_자리.png','두 규칙이 만나는 자리. v1(enhanced markdown, Notion-Version 2026-03-11까지의 기본값): Notion 페이지의 문단, 구분선, 문단 블록을 읽어 오면 블록 사이가 줄바꿈 한 번이라 문단 바로 아래에 하이픈 세 개가 오고, CommonMark로 변환하면 h2와 p가 된다. v2(Notion-flavored Markdown, Notion-Version 2026-12-01부터의 기본값): 블록 사이가 빈 줄 하나라서 p, hr, p가 된다. 가운데 칸은 Notion 문서에 적힌 내용이고 API를 직접 호출해 본 것은 아니다')
b+=P('Notion 안에서는 문단과 구분선이','서로 다른 블록입니다.','붙어 있어도 섞이지 않습니다.')
b+=P('그 글을 줄바꿈 한 번으로 이어서 내보내고,','받는 쪽이 CommonMark 규칙으로 읽으면','구분선이 밑줄로 바뀝니다.')
b+=P('**한쪽에서는 줄바꿈 한 번이 경계이고,','다른 쪽에서는 빈 줄이 경계입니다.**','문제는 두 규칙이 만나는 자리에서 생겼습니다.')
b+=P('문서에는 2026-12-01 버전부터','v2가 기본값이 되고','v1은 받지 않는다고 적혀 있습니다.')
b+=P('이 부분은 문서만 읽었습니다.','API를 직접 호출해 보지는 않았고,','그때 어느 버전을 썼는지도 기록에 없습니다.')
b+=HR()
b+=H1('6. 고치는 방법 세 가지')
b+=H2('직접 쓰는 글: 앞뒤에 빈 줄을 둔다')
b+=P('구분선 줄만 바꾼 파일을','여덟 개 만들어서','변환기마다 돌렸습니다.')
b+=IMG(12,'수_12_터미널_구분선_표기별_결과.png','summary.py의 출력. 문단 바로 아래에 쓴 줄과 결과 태그. markdown-it-py: 하이픈 세 개는 h2 p, 빈 줄을 둔 하이픈 세 개는 p hr p, 별표 세 개와 밑줄 세 개와 띄어 쓴 하이픈 세 개는 p hr p, 하이픈 열 개와 하이픈 한 개는 h2 p, 등호 세 개는 h1 p. marko, mistune, marked, pandoc commonmark, pandoc gfm도 같다. Python-Markdown: 하이픈 세 개와 열 개도 p hr p, 하이픈 한 개와 등호 세 개는 p. pandoc markdown: 빈 줄을 둔 경우만 p hr p, 나머지는 모두 p',S_RUN)
b+=TABLE(['문단 바로 아래에 쓴 줄','CommonMark 쪽 여섯 개','Python-Markdown','pandoc의 markdown 형식'],[
['`---`','제목(h2)','구분선','문단에 합쳐짐'],
['빈 줄 + `---` + 빈 줄','구분선','구분선','구분선'],
['`{**}*`','구분선','구분선','문단에 합쳐짐'],
['`___`','구분선','구분선','문단에 합쳐짐'],
['`- - -`','구분선','구분선','문단에 합쳐짐'],
['`----------`','제목(h2)','구분선','문단에 합쳐짐'],
['`-`','제목(h2)','문단에 합쳐짐','문단에 합쳐짐'],
['`{==}=`','제목(h1)','문단에 합쳐짐','문단에 합쳐짐']])
b+=P('**여덟 개 모두에서 구분선이 된 것은','앞뒤에 빈 줄을 둔 경우뿐입니다.**')
b+=P('별표나 밑줄로 긋는 방법은','CommonMark 쪽에서는 통했습니다.','명세도 Example 105에서 이 방법을 듭니다.')
b+=P('눈에 띄는 줄이 하나 더 있습니다.','하이픈 한 개만 있는 줄도','윗문단을 제목으로 만들었습니다.')
b+=P('명세에는 밑줄의 길이가','얼마든 된다고 적혀 있습니다.','목록을 쓰다 만 줄도 조심해야 합니다.')
b+=IMG(13,'수_13_dingus_빈_줄을_넣은_경우.png','commonmark.js dingus 화면. 입력 칸에서 하이픈 세 개의 앞뒤에 빈 줄을 두자, Preview에 "달리기를 다룬 에세이를 읽었다. 매일 조금씩 달리는 이야기가 좋았다."가 보통 글씨의 문단으로 나오고, 그 아래에 가로선, 그 아래에 "다음에는 소설을 읽을 예정이다."가 나온다',S_DG)
b+=P('빈 줄을 넣은 글을','dingus에 다시 넣은 화면입니다.','문단, 구분선, 문단으로 나왔습니다.')
b+=H2('받아 온 글: 변환하기 전에 빈 줄을 넣는다')
b+=P('받아 온 글은','쓰는 단계에서 고칠 수가 없습니다.')
b+=P('그래서 변환기에 넣기 전에','구분선 앞에 빈 줄을 넣는 함수를','만들어 돌려 봤습니다.')
b+=CODE(r'''import re

RULE = re.compile(r"^ {0,3}-{3,}[ \t]*$")
FENCE = re.compile(r"^ {0,3}(```|~~~)")


def add_blank_before_rule(text: str) -> str:
    lines = text.split("\n")
    result: list[str] = []
    in_code = False
    for line in lines:
        if FENCE.match(line):
            in_code = not in_code
        is_rule = RULE.match(line) is not None and not in_code
        if is_rule and result and result[-1].strip() != "":
            result.append("")
        result.append(line)
    return "\n".join(result)''',[('add_blank_before_rule','#ffd43b'),('result.append("")','#8ce99a')])
b+=BOX('**줄 단위로 보면** (파일 `fix_rules.py`의 함수 부분)','3번째 줄 `RULE`: 하이픈만 세 개 이상 있는 줄을 찾는 정규식이다. 앞의 공백은 세 칸까지, 뒤의 공백은 몇 칸이든 허용한다','4번째 줄 `FENCE`: 코드 블록을 여닫는 줄을 찾는 정규식이다','7번째 줄 `def add_blank_before_rule(text: str) -> str:`: 글 전체를 받아 고친 글을 돌려주는 함수다','8번째 줄: 글을 줄 단위로 나눈다','9~10번째 줄: 결과를 담을 목록과, 지금 코드 블록 안인지 기억할 변수다','12~13번째 줄: 코드 블록을 여닫는 줄을 만나면 안과 밖을 뒤집는다','14번째 줄: 코드 블록 밖이고 정규식에 맞으면 구분선 줄로 본다','15~16번째 줄: 구분선 줄인데 바로 앞줄이 비어 있지 않으면 빈 줄을 하나 넣는다','17~18번째 줄: 원래 줄을 넣고, 끝나면 다시 이어 붙여 돌려준다')
b+=IMG(14,'수_14_터미널_빈_줄을_넣는_전처리.png','note_notion_like.md의 내용: # 제목 한 줄, 문단 두 줄, 하이픈 세 개, 문단 한 줄, 그리고 안에 하이픈 세 개가 든 코드 블록. python3 fix_rules.py note_notion_like.md의 결과는 고치기 전 h1 h2 p pre, 고친 뒤 h1 p hr p pre. note_stuck.md는 고치기 전 h2 p, 고친 뒤 p hr p',S_RUN)
b+=P('제목이 됐던 문단이 문단으로 돌아왔고,','구분선이 생겼습니다.','코드 블록 안의 `---`는 그대로 뒀습니다.')
b+=P('주의할 점이 있습니다.','밑줄로 제목을 쓴 글에 이 함수를 쓰면','그 제목이 문단과 구분선으로 바뀝니다.')
b+=P('제목을 `#`로만 적는 형식에서','받아 온 글에만 써야 합니다.','Notion 문서의 v1 형식은 `#` 방식만 보입니다.')
b+=P('코드 블록을 가리는 부분도','간단하게만 만들었습니다.','들여쓰기로 만든 코드 블록은 가리지 못합니다.')
b+=H2('미리 잡기: markdownlint로 검사한다')
b+=IMG(15,'수_15_터미널_markdownlint로_미리_잡기.png','markdownlint note_stuck.md의 결과 세 줄: MD022 blanks-around-headings(제목 아래에 빈 줄이 없다), MD041 first-line-heading, MD026 no-trailing-punctuation(제목 끝에 마침표가 있다). 아래 화면: MD003의 style을 atx로 정한 lint_atx.json으로 검사하면 note_stuck.md에 MD003 heading-style Expected: atx; Actual: setext 오류가 나고, 빈 줄을 넣은 note_blank.md에는 아무것도 나오지 않는다',S_RUN)
b+=P('검사 도구도 같은 규칙으로 읽습니다.','기본 설정의 결과에','제목 이야기가 나옵니다.')
b+=TABLE(['규칙','뜻','여기서 알려 주는 것'],[
['MD022','제목 앞뒤에는 빈 줄이 있어야 한다','문단을 제목으로 보고 있다'],
['MD026','제목 끝에 문장부호가 있다','마침표로 끝난 문장이 제목이 됐다'],
['MD003','제목 방식을 하나로 맞춘다','`atx`로 정해 두면 밑줄 방식 제목이 오류로 잡힌다']])
b+=P('**제목을 `#`로만 쓰기로 정했다면,','MD003을 `atx`로 두는 것만으로','잘못 생긴 제목을 찾을 수 있습니다.**')
b+=HR()
b+=H1('7. 정리')
b+=IMG(16,'수_16_정리카드.png','구분선을 쓸 때 기억할 네 가지. 하이픈 세 개에는 뜻이 둘이다: 혼자 있으면 구분선, 글 바로 아래에 있으면 Setext 제목의 밑줄. 문단 전체가 제목이 된다: 빈 줄 없이 이어진 여러 줄이 통째로 들어간다. 빈 줄이 가장 안전하다: 앞뒤에 빈 줄을 둔 경우만 변환기 여덟 개 모두에서 구분선이 됐다. 형식이 바뀌는 자리를 본다: 블록 사이를 줄바꿈 한 번으로 잇는 형식에서 받아 온 글은 구분선이 문단에 붙어서 온다')
b+=TABLE(['노트의 기록','확인 결과','근거'],[
['블록 사이 빈 줄이 사라짐','문서와 맞다','Notion 문서: v1은 블록 사이가 줄바꿈 한 번이다'],
['구분선 `---`가 앞 문단에 붙음','문서와 맞다 (제 추론 포함)','같은 표에서 따라 나온다. API는 호출하지 않았다'],
['앞 문단 전체가 제목으로 바뀜','맞다','CommonMark 명세 Example 95, 변환기 여섯 개 실행'],
['긴 제목 때문에 모바일 가로 스크롤','재현하지 못했다','Chromium 375px 기본 스타일에서는 줄이 바뀌었다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인(실행): 문단 바로 아래의 `---`는 CommonMark 쪽 변환기 여섯 개에서 윗문단 전체를 `<h2>`로 만든다. 앞뒤에 빈 줄을 두면 여덟 개 모두에서 구분선이 된다','확인(실행): Python-Markdown과 pandoc의 markdown 형식은 여러 줄 문단을 다르게 읽는다. 윗문단이 한 줄이면 여덟 개 모두 제목으로 읽는다','확인(실행): 제목이 되면 Chromium 기본 스타일에서 글자가 16px에서 24px로, 굵기가 400에서 700으로 바뀐다','확인(공식 문서): Setext 제목의 정의와 우선순위, 네 가지 해석, Notion v1과 v2의 블록 사이 규칙과 기본값이 바뀌는 버전','확인하지 못한 것: Notion API의 실제 출력, 그때 쓴 Notion-Version과 변환기, 가로 스크롤이 생긴 조건','제 추론: 구분선이 문단에 붙은 까닭이 v1의 줄바꿈 규칙이라는 것, 두 변환기가 다르게 읽는 까닭')
b+=HR()
b+=H1('알게 된 것')
b+=P('**`---`는 자리에 따라','뜻이 달라지는 기호였습니다.**','혼자 있으면 선이고, 글 아래에 있으면 밑줄입니다.')
b+=P('변환기가 틀린 것이 아니라','명세대로 읽은 결과였습니다.')
b+=P('**문제는 문법 하나가 아니라','형식 두 개가 만나는 자리에 있었습니다.**')
b+=P('구분선 앞뒤에 빈 줄을 두는 습관이','가장 값싼 해결이었습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[CommonMark 명세 0.31.2 - 4.1 Thematic breaks|https://spec.commonmark.org/0.31.2/#thematic-breaks]]')
b+=P('[[CommonMark 명세 0.31.2 - 4.3 Setext headings|https://spec.commonmark.org/0.31.2/#setext-headings]]')
b+=P('[[CommonMark dingus (시험 도구)|https://spec.commonmark.org/dingus/]]')
b+=P('[[GitHub Flavored Markdown 명세|https://github.github.com/gfm/]]')
b+=P('[[Daring Fireball - Markdown: Syntax|https://daringfireball.net/projects/markdown/syntax]]')
b+=P('[[Notion 개발자 문서 - Enhanced markdown format (v1, deprecated)|https://developers.notion.com/guides/data-apis/enhanced-markdown]]')
b+=P('[[Notion 개발자 문서 - Migrate to Notion-flavored Markdown (v2)|https://developers.notion.com/guides/data-apis/migrate-to-notion-flavored-markdown]]')
b+=P('[[Notion 개발자 문서 - Working with markdown content|https://developers.notion.com/guides/data-apis/working-with-markdown-content]]')
b+=P('[[markdownlint - Rules|https://github.com/DavidAnson/markdownlint/blob/main/doc/Rules.md]]')
b+=P('[[Python-Markdown 문서|https://python-markdown.github.io/]]')
b+=P('[[Pandoc 사용자 매뉴얼|https://pandoc.org/MANUAL.html]]')
b+=P('#Markdown #마크다운 #CommonMark #Setext #구분선 #Notion #NotionAPI #markdownlint #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/wed/2026-12-16_수_Markdown_구분선_오류_해결.html'))
print('ok')
