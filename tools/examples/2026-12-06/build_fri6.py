from lib import *
# 대표 예시: 독서 노트의 쪽수를 다루는 짧은 스크립트 폴더 reading-notes-words (lib_call.py, fw_call.py, fake_server.py, layers.py)
T='[AI활용] SDK란? API·라이브러리·프레임워크 차이'
S_RH='출처: Red Hat "SDK(소프트웨어 개발 키트, Software Development Kit)란?"(redhat.com/ko/topics/cloud-native-apps/what-is-SDK), 2026-12-06 캡처. 점 세 개는 중간의 안내 링크 한 줄을 생략했다는 표시입니다'
S_MDN='출처: MDN Web Docs 용어 사전 "API"(developer.mozilla.org/ko/docs/Glossary/API), 2026-12-06 캡처'
S_WD='출처: web.dev "The difference between JavaScript libraries and frameworks"(web.dev/articles/js-libraries-vs-frameworks), 2026-12-06 캡처. 한국어 화면은 기계 번역이어서 영어 원문을 캡처했습니다'
S_PY='출처: Python 공식 문서 "unittest — 단위 테스트 프레임워크"(docs.python.org/ko/3/library/unittest.html), 2026-12-06 캡처'
S_FA='출처: FastAPI 공식 문서 "첫걸음"(fastapi.tiangolo.com/ko/tutorial/first-steps/), 2026-12-06 캡처'
S_GH='출처: GitHub openai/openai-python 저장소(github.com/openai/openai-python)의 첫 화면과 httpx2.md, 2026-12-06 캡처. 두 화면에서 필요한 부분만 잘라 한 장에 모았습니다'
S_RUN='리눅스 환경의 Python 3.13.18에서 실제로 실행한 명령과 출력을 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
S_PIP='리눅스 환경의 pip 26.2.1에서 실제로 실행한 명령과 출력을 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
b=''
b+=IMG(1,'금_01_썸네일.png','대표 이미지(썸네일)')
b+=P('SDK라는 말의 뜻이 궁금해서','이렇게 물어본 적이 있습니다.')
b+=Q('sdk 정의랑 풀네임 알려줘','추가로 관련된 내용을 저수준부터 고수준 라이브러리나 프레임워크까지 흐름을 정리해줘')
b+=P('8월에 정리해 둔 노트에는','"주도권 차이가 핵심 구분선이다"라는','줄이 있습니다.')
b+=P('다만 그 노트는 LLM과 나눈 대화를','정리한 것이라 확인이 필요했습니다.')
b+=P('이번에 공식 자료를 찾아 읽고,','짧은 코드를 실행해서 확인했습니다.')
b+=P('결론부터 적으면,','**==SDK는 Software Development Kit(소프트웨어 개발 키트)의 줄임말입니다. 특정 플랫폼이나 제품에 맞춰 개발할 수 있도록 제작사가 내놓는 도구 묶음입니다. API는 기능과 규칙을 정한 약속이고, 라이브러리는 내 코드가 부르는 코드, 프레임워크는 내 코드를 불러 주는 코드입니다. 이름은 섞여 쓰여서, 같은 도구가 library라고도 SDK라고도 불립니다. 저수준에서 고수준으로 가는 흐름은 위층 도구가 아래층 도구를 필요로 하는 구조였습니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-06','대상: SDK·API·라이브러리·프레임워크라는 말의 뜻. 실행은 Python 3.13.18과 pip 26.2.1','근거: Red Hat의 설명 페이지(한국어, 2023-08-02 공개), MDN Web Docs(한국어), web.dev(2022-05-23 갱신), Python 공식 문서, FastAPI 공식 문서, GitHub 저장소(openai-python, langchain, langgraph), 설치된 패키지의 설명문','SDK의 정의는 Red Hat의 설명 페이지를 기준으로 삼았습니다. 표준 문서에서의 정의는 찾아보지 않았습니다','제 기록: 위의 질문과 8월 노트의 줄입니다','실행 화면: 리눅스 환경에서 실제로 실행한 명령과 출력을 옮겨 그린 것입니다. Windows에서는 확인하지 않았습니다','버전: Python 문서는 캡처한 날의 3.15.2 화면이고, 실행은 3.13.18에서 했습니다. 오류 메시지의 줄 번호는 버전에 따라 다를 수 있습니다','설치하지 않은 패키지: openai, langchain, langgraph, langchain-openai는 설치하지 않고 저장소의 pyproject.toml과 README만 읽었습니다','사용 후기가 아니라 공식 자료와 짧은 실행을 맞춰 본 글입니다')
b+=HR()
b+=H1('1. SDK의 풀네임과 정의')
b+=IMG(2,'금_02_RedHat_SDK란.png','Red Hat "SDK(소프트웨어 개발 키트, Software Development Kit)란?" 페이지. 요약: 소프트웨어 개발 키트(SDK)는 (일반적으로) 하드웨어 플랫폼, 운영 체제 또는 프로그래밍 언어 제작사가 제공하는 일련의 툴입니다. "SDK를 사용해야 하는 이유": 일반적으로 기본 SDK에는 컴파일러, 디버거, API가 포함되지만 설명서, 라이브러리, 편집기, 런타임/개발 환경, 테스트/분석 툴도 포함될 수 있습니다',S_RH)
b+=P('풀네임은 **Software Development Kit**입니다.','우리말로는 소프트웨어 개발 키트입니다.')
b+=P('Red Hat의 설명 페이지는','SDK를 이렇게 요약합니다.')
b+=P('"**(일반적으로) 하드웨어 플랫폼, 운영 체제 …','또는 프로그래밍 언어 제작사가 제공하는','일련의 툴**"')
b+=P('같은 페이지는 SDK를','조립식 옷장에 들어 있는','도구 키트에 비유합니다.')
b+=P('무엇인가를 만드는 데 필요한 도구를','만든 쪽이 한데 모아 준다는 뜻입니다.')
b+=TABLE(['구분','Red Hat 페이지에 적힌 것'],[
['기본으로 들어가는 것','컴파일러, 디버거, API'],
['더 들어갈 수 있는 것','설명서, 라이브러리, 편집기, 런타임/개발 환경, 테스트/분석 툴, 드라이버, 네트워크 프로토콜'],
['일부 SDK에 들어 있는 것','예시 또는 기본 테스트 프로젝트'],
['예로 든 SDK','Java 개발 키트(JDK), Windows 7 SDK, MacOS X SDK, iPhone SDK']])
b+=P('표에서 두 가지를 읽을 수 있습니다.')
b+=P('**라이브러리는 SDK에 들어갈 수 있는','구성품 가운데 하나입니다.**','SDK 쪽이 더 큰 묶음입니다.')
b+=P('그리고 내용물이 정해져 있지 않습니다.','"**키트에 포함된 내용물은','제작사마다 다릅니다**"라고 적혀 있습니다.')
b+=P('서비스의 API나 프로토콜','하나를 위한 패키지에도','SDK라는 이름이 붙어 있습니다.')
b+=TABLE(['이름','무엇을 위한 것인가','SDK라고 적힌 곳'],[
['OpenAI Python SDK','OpenAI REST API를 Python에서 쓰기 위한 것','openai-python 저장소의 httpx2.md'],
['mcp 2.3.0','Model Context Protocol','설치된 패키지의 Summary: "Model Context Protocol SDK"']])
b+=P('Red Hat이 든 예와는 대상이 다릅니다.','무엇에 맞춰 쓰는 묶음인지를 말하는','이름이라는 점은 같아 보입니다.')
b+=P('(이 문단은 두 예를 보고 적은','제 해석입니다.)')
b+=HR()
b+=H1('2. API·라이브러리·SDK·프레임워크')
b+=P('SDK 설명에는 API와 라이브러리가','계속 같이 나옵니다.')
b+=P('프레임워크까지 더해','네 단어를 나란히 놓았습니다.')
b+=IMG(3,'금_03_도식_네_단어.png','자주 섞여 쓰이는 네 단어. API(Application Programming Interface)는 약속: 소프트웨어가 서로 주고받을 때 지키는 기능과 규칙의 집합, 계약(인터페이스). 라이브러리(Library)는 부품: 필요할 때 가져다 부르는 코드. SDK(Software Development Kit)는 묶음: 특정 플랫폼이나 제품에 맞춰 개발하도록 제작사가 제공하는 도구 묶음. 프레임워크(Framework)는 뼈대: 정해진 때에 내 코드를 불러 준다. 라이브러리와 프레임워크는 누가 누구를 부르나로 갈린다')
b+=P('약속, 부품, 묶음, 뼈대라는 말은','외우기 쉽게 제가 붙인 것입니다.','뜻은 아래 자료에서 가져왔습니다.')
b+=H2('API: 소프트웨어끼리 지키는 약속')
b+=IMG(4,'금_04_MDN_API란.png','MDN 용어 사전 "API": API(Application Programming Interface)는 소프트웨어 프로그램(애플리케이션) 내부에 존재하는 기능 및 규칙의 집합입니다. API를 제공하는 애플리케이션과 서드파티 소프트웨어 및 하드웨어 등의 것들 사이의 간단한 계약(인터페이스)이라고도 볼 수 있습니다',S_MDN)
b+=P('MDN은 API를','"**기능 및 규칙의 집합**"이라고 설명합니다.')
b+=P('API를 제공하는 쪽과 쓰는 쪽 사이의','"**간단한 계약(인터페이스)**"이라고도 합니다.')
b+=P('SDK와의 관계는 Red Hat 페이지에 있습니다.','"**대부분의 SDK에는','API가 포함되어 있습니다.**"')
b+=H2('라이브러리와 프레임워크: 누가 누구를 부르나')
b+=IMG(5,'금_05_webdev_라이브러리와_프레임워크.png','web.dev 글의 "Examples of libraries and frameworks" 대목. For a library, your app code calls the library code. For a framework, your app code is called by the framework. Library: Libraries tend to be simpler than frameworks and offer a narrow scope of functionality. If you pass an input to a method and receive an output, you probably used a library.',S_WD)
b+=P('Google이 운영하는 web.dev는','두 문장으로 나눕니다.')
b+=TABLE(['','web.dev의 문장','뜻'],[
['라이브러리','"For a library, your app code calls the library code."','내 앱의 코드가 라이브러리의 코드를 부른다'],
['프레임워크','"For a framework, your app code is called by the framework."','내 앱의 코드가 프레임워크에게 불린다']])
b+=P('**부르는 방향이 반대입니다.**')
b+=P('같은 글에는 이런 설명도 있습니다.')
b+=TABLE(['','web.dev의 설명 (옮겨 적음)'],[
['라이브러리','프레임워크보다 단순하고 기능의 범위가 좁은 편이다. 입력을 넘기고 결과를 돌려받았다면 아마 라이브러리를 쓴 것이다'],
['프레임워크','일이 언제, 어떻게 일어날지를 개발자가 온전히 쥐고 있지 않다. 프레임워크가 라이브러리를 품을 수도 있다']])
b+=P('JavaScript를 기준으로 쓴 글입니다.','다만 글머리에서 일부 내용은','다른 환경에도 해당한다고 밝힙니다.')
b+=P('Python에서도 그런지는','실행해서 확인했습니다.')
b+=HR()
b+=H1('3. 실행으로 확인: 누가 누구를 부르나')
b+=P('Python에 기본으로 들어 있는','모듈 두 개를 썼습니다.','따로 설치한 것은 없습니다.')
b+=TABLE(['모듈','Python 문서의 제목','이 글에서의 역할'],[
['`statistics`','statistics — 수학 통계 함수','라이브러리 쪽 예'],
['`unittest`','unittest — 단위 테스트 프레임워크','프레임워크 쪽 예']])
b+=P('먼저 라이브러리 쪽입니다.','독서 노트의 쪽수 평균을 구하는 코드인데,','일부러 빈 목록을 넣었습니다.')
b+=CODE('''import statistics

pages = []
print(statistics.mean(pages))''',[('statistics.mean(pages)','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 이름 `lib_call.py`)','1번째 줄 `import statistics`: 통계 함수가 든 표준 모듈을 가져온다','3번째 줄 `pages = []`: 쪽수를 담을 목록. 일부러 비워 뒀다','4번째 줄 `statistics.mean(pages)`: 평균을 구하는 함수를 **내 코드가 직접 부른다**. Python 문서에 따르면 데이터가 비어 있으면 `StatisticsError`가 난다')
b+=P('오류를 일부러 낸 이유가 있습니다.','오류 메시지에는 어떤 코드가','어떤 코드를 불렀는지가 찍힙니다.')
b+=P('다음은 프레임워크 쪽입니다.','쪽수의 합이 맞는지 검사하는 테스트입니다.')
b+=CODE('''import traceback
import unittest


class ReadingNotesTest(unittest.TestCase):
    def test_pages(self):
        traceback.print_stack()
        self.assertEqual(sum([100, 200, 300]), 600)


unittest.main()''',[('traceback.print_stack()','#ffd43b'),('unittest.main()','#ffa8a8'),('test_pages','#8ce99a')])
b+=BOX('**줄 단위로 보면** (파일 이름 `fw_call.py`)','1번째 줄 `import traceback`: 호출 경로를 출력하는 표준 모듈을 가져온다','2번째 줄 `import unittest`: 테스트를 실행해 주는 표준 모듈을 가져온다','5번째 줄 `class ReadingNotesTest(unittest.TestCase)`: unittest가 정해 둔 틀 `TestCase`를 물려받아 테스트 케이스를 만든다','6번째 줄 `def test_pages(self)`: 테스트 하나. 이름이 `test`로 시작하는 메서드를 unittest가 테스트로 알아본다','7번째 줄 `traceback.print_stack()`: 이 줄에 오기까지 거친 호출 경로를 출력한다','8번째 줄 `self.assertEqual(...)`: 100, 200, 300의 합이 600인지 검사한다','11번째 줄 `unittest.main()`: 이 파일에서 테스트를 찾아 실행하는 일을 unittest에 맡긴다','`test_pages()`를 부르는 줄은 이 파일 어디에도 없다')
b+=IMG(6,'금_06_터미널_누가_누구를_불렀나.png','python3 lib_call.py 결과: Traceback에 lib_call.py 4번째 줄 print(statistics.mean(pages))가 먼저, 그 아래에 statistics.py 490번째 줄 mean이 찍히고 "statistics.StatisticsError: mean requires at least one data point"로 끝난다. python3 fw_call.py 결과: fw_call.py 11번째 줄 unittest.main()에서 시작해 unittest의 main.py, runner.py, suite.py, case.py를 지나 fw_call.py 7번째 줄 test_pages에 도착한다. 이어서 "Ran 1 test", "OK"',S_RUN)
b+=P('첫 줄의 "most recent call last"는','나중에 부른 것이 아래에 온다는 뜻입니다.','위에서 아래로 읽으면 부른 순서가 됩니다.')
b+=TABLE(['파일','위에서 아래로 찍힌 순서','읽으면'],[
['`lib_call.py`','내 코드 4번째 줄 → `statistics.py`의 `mean`','내 코드가 라이브러리를 불렀다'],
['`fw_call.py`','내 코드 11번째 줄 → unittest의 파일들 → 내 코드 7번째 줄','내 코드가 시작만 시켰고, unittest가 내 메서드를 불렀다']])
b+=P('`fw_call.py`의 두 줄 사이에는','unittest의 코드가 **열 단계** 있습니다.','화면에는 그중 네 단계만 옮겼습니다.')
b+=IMG(7,'금_07_도식_누가_누구를_부르나.png','실행 기록으로 본 호출 순서. 라이브러리: 내 코드(lib_call.py 4번째 줄)가 statistics.mean을 부른다. 흐름의 시작과 끝이 내 코드에 있다. 프레임워크: 내 코드(fw_call.py 11번째 줄, unittest.main())가 한 번 시작시키면 unittest가 열 단계를 거쳐 내 코드(fw_call.py 7번째 줄, test_pages)를 부른다. 내 메서드를 부르는 줄은 내 코드 어디에도 없다')
b+=P('**`test_pages()`를 부른 것은 제가 아닙니다.**','unittest가 이름을 보고 찾아서 불렀습니다.')
b+=P('제가 한 일은 두 가지입니다.','정해진 틀에 맞춰 메서드를 적었고,','`unittest.main()`으로 시작을 시켰습니다.')
b+=IMG(8,'금_08_Python문서_unittest.png','Python 공식 문서 "unittest — 단위 테스트 프레임워크". 소스 코드: Lib/unittest/__init__.py. The unittest unit testing framework was originally inspired by JUnit and has a similar flavor as major unit testing frameworks in other languages.',S_PY)
b+=P('Python 문서의 제목부터','"**unittest — 단위 테스트 프레임워크**"입니다.')
b+=P('이름 규칙도 같은 문서에 있습니다.','이름이 `test`로 시작하는 메서드가','테스트라는 것을 실행기에 알려 준다고 합니다.')
b+=P('웹 프레임워크의 문서에도','같은 구조가 적혀 있습니다.')
b+=IMG(9,'금_09_FastAPI문서_경로_처리_함수.png','FastAPI 문서 "첫걸음"의 "4 단계: 경로 처리 함수 정의". @app.get("/") 아래에 async def root() 함수를 적은 예제와 설명: 이것은 파이썬 함수입니다. URL "/"에 대한 GET 작동을 사용하는 요청을 받을 때마다 FastAPI에 의해 호출됩니다',S_FA)
b+=P('"**요청을 받을 때마다','FastAPI에 의해 호출됩니다.**"')
b+=P('함수는 내가 적지만,','언제 부를지는 FastAPI가 정합니다.')
b+=P('8월 노트의 "주도권"이라는 말은','이 호출 방향을 가리킨 것으로 읽었습니다.')
b+=BOX('**확인 범위**','`statistics`와 `unittest`는 직접 실행해서 호출 순서를 확인했습니다','FastAPI는 문서의 문장만 확인했습니다. 실행한 환경에 FastAPI가 설치되어 있지 않아 실행하지 않았습니다','unittest가 거친 열 단계는 Python 3.13.18에서 센 것입니다. 버전이 다르면 단계 수가 다를 수 있습니다')
b+=HR()
b+=H1('4. 같은 도구에 붙은 두 이름')
b+=P('여기까지 보면 네 단어가','깔끔하게 나뉠 것 같습니다.','실제 이름표는 그렇지 않았습니다.')
b+=IMG(10,'금_10_OpenAI_저장소의_두_이름.png','GitHub openai/openai-python 저장소. 저장소 소개(About)는 "The official Python library for the OpenAI API". 같은 저장소의 안내 문서 httpx2.md 첫 문단은 "The OpenAI Python SDK now uses HTTPX2 for its synchronous and asynchronous HTTP clients."',S_GH)
b+=P('OpenAI의 Python 저장소입니다.','소개 문구에는 **library**라고 적고,','같은 저장소의 문서에는 **SDK**라고 적습니다.')
b+=P('다른 패키지도 살펴봤습니다.','스스로 붙인 이름을 모았습니다.')
b+=TABLE(['패키지','스스로 붙인 이름','적혀 있는 곳'],[
['openai (Python)','library, SDK','저장소 소개와 README / 같은 저장소의 httpx2.md'],
['starlette 1.7.0','library, framework, toolkit','패키지의 Summary / 설명문 첫머리 / 설명문의 "Framework or Toolkit" 대목'],
['mcp 2.3.0','SDK','패키지의 Summary'],
['requests 2.34.2','library','패키지의 설명문'],
['unittest','framework','Python 문서의 제목']])
b+=P('Starlette의 설명문에는','이런 구절이 있습니다.')
b+=P('"**either as a complete framework,','or as an ASGI toolkit**"')
b+=P('통째로 뼈대로 써도 되고,','필요한 부품만 골라 써도 된다는 뜻입니다.')
b+=P('왜 이름이 섞일까요.','네 단어를 붙이는 기준이','서로 다르기 때문이라고 이해했습니다.')
b+=TABLE(['단어','무엇을 보고 붙이는 이름인가'],[
['API','무엇을 약속했는가 (기능과 규칙)'],
['라이브러리, 프레임워크','누가 누구를 부르는가'],
['SDK','누가, 무엇에 맞춰 쓰라고 내놓은 묶음인가']])
b+=P('OpenAI의 패키지에 대어 보면,','내 코드가 불러 쓰니 라이브러리이고,','OpenAI가 자기 API에 맞춰 내놓았으니 SDK입니다.')
b+=P('(이 표와 문단은 자료를 읽고 정리한','제 해석입니다. 자료에 이렇게','적혀 있는 것은 아닙니다.)')
b+=HR()
b+=H1('5. 저수준에서 고수준까지')
b+=P('질문의 뒷부분으로 넘어갑니다.','저수준부터 고수준까지의 흐름입니다.')
b+=P('설치된 패키지가 스스로 적어 둔','설명부터 봤습니다.')
b+=CODE('pip show httpx2 httpcore2 h11',[('pip show','#ffd43b')])
b+=BOX('**줄 단위로 보면**','`pip show <패키지 이름>`: 설치된 패키지의 정보를 보여 준다. 이름을 여러 개 적을 수 있다','결과의 `Summary`: 패키지가 스스로 적어 둔 한 줄 설명','결과의 `Requires`: 이 패키지가 필요로 하는 패키지','결과의 `Required-by`: 설치된 것 가운데 이 패키지를 필요로 하는 패키지')
b+=IMG(11,'금_11_터미널_패키지가_적어_둔_설명과_의존성.png','pip show httpx2 httpcore2 h11 결과. httpx2 2.13.1: Summary "The next generation HTTP client.", Requires anyio, httpcore2, idna, truststore. httpcore2 2.13.1: Summary "A minimal low-level HTTP client.", Requires h11, truststore. h11 0.16.0: Summary "A pure-Python, bring-your-own-I/O implementation of HTTP/1.1", Requires 없음, Required-by httpcore2, uvicorn. pip show mcp 결과: Summary "Model Context Protocol SDK", Requires에 httpx2, starlette, uvicorn 등',S_PIP)
b+=TABLE(['패키지','스스로 적은 설명','필요로 하는 패키지'],[
['httpx2','The next generation HTTP client.','anyio, **httpcore2**, idna, truststore'],
['httpcore2','A minimal **low-level** HTTP client.','**h11**, truststore'],
['h11','A pure-Python, bring-your-own-I/O implementation of HTTP/1.1','없음']])
b+=P('**httpx2는 httpcore2를 필요로 하고,','httpcore2는 h11을 필요로 합니다.**','h11은 아무것도 필요로 하지 않습니다.')
b+=P('httpcore2는 스스로를','"low-level", 곧 저수준이라고 적습니다.','설명문을 읽으면 뜻이 드러납니다.')
b+=TABLE(['패키지','설명문에 적힌 것 (옮겨 적음)'],[
['h11','HTTP/1.1을 구현한 것. 입출력 코드는 전혀 들어 있지 않다. 그대로는 바로 쓸 수 없고, HTTP로 말하는 프로그램을 만드는 데 쓰는 toolkit이다'],
['httpcore2','하는 일은 하나, HTTP 요청 보내기다. 리다이렉트, 인증 헤더 만들기, 쿠키, JSON 처리 같은 것은 하지 않는다'],
['httpx2','기능을 다 갖춘 HTTP client 라이브러리. requests와 대체로 호환되는 API를 준다']])
b+=P('**아래로 갈수록 하는 일이 좁아지고,','나머지는 쓰는 쪽이 챙겨야 합니다.**')
b+=P('위로 갈수록 그 일을 대신 해 주니,','쓰는 쪽은 할 일만 짧게 적습니다.')
b+=P('(저수준과 고수준을 이렇게 푼 것은','설명문을 읽고 적은 제 정리입니다.)')
b+=H2('요청 한 줄이 실제로 거친 층')
b+=P('적혀 있는 대로 실제로도','층을 거치는지 확인했습니다.','3번처럼 오류 메시지를 읽는 방법입니다.')
b+=P('연습용 서버를 하나 만들었습니다.','HTTP 형식이 아닌 답을 돌려주는 서버입니다.')
b+=CODE('''import socket

server = socket.create_server(("127.0.0.1", 8010))
while True:
    conn, _ = server.accept()
    conn.recv(1024)
    conn.sendall(b"hello, this is not HTTP\\r\\n\\r\\n")
    conn.close()''',[('b"hello, this is not HTTP\\r\\n\\r\\n"','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 이름 `fake_server.py`)','`import socket`: 네트워크 연결을 직접 다루는 표준 모듈을 가져온다','`socket.create_server(("127.0.0.1", 8010))`: 내 컴퓨터의 8010번 포트에서 연결을 기다리는 소켓을 만든다','`while True:`: 아래 네 줄을 계속 되풀이한다','`conn, _ = server.accept()`: 연결이 들어오면 받아들인다. `conn`으로 그 상대와 주고받는다','`conn.recv(1024)`: 상대가 보낸 요청을 읽는다. 읽은 내용은 쓰지 않는다','`conn.sendall(b"hello, ...")`: HTTP 형식이 아닌 글자를 그대로 보낸다','`conn.close()`: 연결을 닫는다')
b+=P('이 서버에 요청을 한 줄 보냅니다.')
b+=CODE('''import httpx2

httpx2.get("http://127.0.0.1:8010/notes")''',[('httpx2.get','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 이름 `layers.py`)','1번째 줄 `import httpx2`: HTTP client 라이브러리를 가져온다','3번째 줄 `httpx2.get("http://127.0.0.1:8010/notes")`: 연습용 서버의 `/notes` 주소로 GET 요청을 보낸다','이 파일에 httpcore2나 h11이라는 이름은 나오지 않는다')
b+=IMG(12,'금_12_터미널_요청_한_줄이_거친_층.png','터미널 1에서 python3 fake_server.py로 연습용 서버를 띄우고, 터미널 2에서 python3 layers.py를 실행했을 때의 오류 메시지. 아래 덩어리: layers.py 3번째 줄 httpx2.get에서 시작해 httpx2/_api.py의 get과 request, httpx2/_client.py의 request, send, _send_handling_auth, _send_handling_redirects, _send_single_request, httpx2/_transports/default.py의 handle_request로 이어진다. 위 덩어리: httpx2/_transports/default.py에서 httpcore2/_sync/connection_pool.py, connection.py, http11.py로 내려가고, "with map_exceptions({h11.RemoteProtocolError: RemoteProtocolError})" 줄 다음에 "httpcore2.RemoteProtocolError: illegal status line"이 찍힌다. 맨 마지막 줄은 "httpx2.RemoteProtocolError: illegal status line"',S_RUN)
b+=P('덩어리가 둘입니다.','**아래 덩어리부터** 읽으면 순서가 맞습니다.')
b+=TABLE(['층 (지나간 순서)','오류 메시지에 찍힌 것'],[
['① 내 코드','`layers.py` 3번째 줄의 `httpx2.get(...)`'],
['② httpx2','`httpx2/_api.py`의 `get` → `_client.py`의 `send`, `_send_handling_auth`, `_send_handling_redirects` → `_transports/default.py`'],
['③ httpcore2','`httpcore2/_sync/connection_pool.py` → `connection.py` → `http11.py`의 `_receive_event`'],
['④ h11','`http11.py`의 코드 줄에 `h11.RemoteProtocolError`라는 이름이 보인다. h11의 파일은 찍히지 않았다']])
b+=P('**제 코드는 한 줄인데,','그 한 줄이 httpx2를 지나','httpcore2까지 내려갔습니다.**')
b+=P('오류 내용은 "illegal status line"입니다.','MDN에 따르면 상태 줄(status line)은','HTTP 응답의 시작 줄입니다.')
b+=P('연습용 서버가 HTTP의 약속을 어겼고,','아래층이 그것을 알아챈 것입니다.')
b+=P('오류의 이름도 층마다 달랐습니다.','같은 `RemoteProtocolError`인데','앞에 붙은 패키지 이름이 바뀝니다.')
b+=P('위 덩어리에는 `httpcore2.`가,','맨 끝 줄에는 `httpx2.`가 붙어 있습니다.')
b+=BOX('**화면에 넣지 않은 확인**','이 오류에 연결된 원인을 거슬러 올라가 보니, 맨 처음 오류는 h11의 `RemoteProtocolError`였습니다. h11 → httpcore2 → httpx2 순서로 이름이 바뀌며 제 코드까지 올라왔습니다','오류의 `__cause__`와 `__context__`를 따라가는 짧은 코드로 확인했고, 그 코드는 글에 싣지 않았습니다')
b+=P('httpx2 쪽 함수 이름에는','`_send_handling_auth`와','`_send_handling_redirects`가 보입니다.')
b+=P('httpcore2가 하지 않는다고 적은','인증과 리다이렉트를','위층이 맡는 것으로 보입니다.')
b+=P('(함수 이름을 보고 적은 제 추론입니다.','안쪽 코드를 따라가 확인하지는 않았습니다.)')
b+=H2('그 위에 SDK와 프레임워크가 올라간다')
b+=P('여기서부터는 설치하지 않고','저장소의 pyproject.toml만 읽었습니다.')
b+=P('이 파일의 `dependencies` 항목에','필요로 하는 패키지가 적혀 있습니다.')
b+=TABLE(['패키지 (버전)','스스로 적은 설명','dependencies에 적힌 패키지'],[
['openai (3.65.0)','The official Python library for the openai API','**httpx2**, pydantic, typing-extensions, anyio, sniffio, jiter'],
['langchain-openai (1.8.7)','An integration package connecting OpenAI and LangChain','langchain-core, certifi, **openai**, tiktoken'],
['langchain (1.5.2)','README: LangChain is a framework for building agents and LLM-powered applications.','langchain-core, **langgraph**, pydantic'],
['langgraph (1.2.25)','README: Low-level orchestration framework for building stateful agents.','langchain-core, langgraph-checkpoint, langgraph-sdk, langgraph-prebuilt, xxhash, pydantic']])
b+=P('**openai는 httpx2를 필요로 합니다.**','앞에서 본 세 층 위에','SDK가 올라서는 모양입니다.')
b+=P('langchain-openai는 openai를 필요로 합니다.','설명에 적힌 대로 OpenAI와 LangChain을','이어 주는 패키지입니다.')
b+=IMG(13,'금_13_도식_층과_의존성.png','고수준에서 저수준까지의 층. 내 앱, 프레임워크(langchain 1.5.2, langgraph 1.2.25), 연결 패키지(langchain-openai 1.8.7), SDK(openai 3.65.0), HTTP client 라이브러리(httpx2 2.13.1), 저수준 HTTP client(httpcore2 2.13.1), 프로토콜 구현(h11 0.16.0), 약속(HTTP와 서비스가 공개한 API) 순서. langchain-openai는 openai를, openai는 httpx2를, httpx2는 httpcore2를, httpcore2는 h11을 필수 의존성으로 둔다. langchain과 langchain-openai 사이는 선택 의존성. 버전과 의존성은 2026-12-06 기준')
b+=BOX('**그림을 읽을 때 주의할 점**','의존성은 이 흐름에 드는 것만 그렸습니다. 전체 목록은 위의 표에 있습니다','langchain의 `dependencies`에는 langchain-openai가 없습니다. 선택 의존성 `openai`에 들어 있어, 쓸 때 골라서 설치하는 패키지입니다','깔끔한 사다리가 아닙니다. langchain은 langgraph를 필요로 하고, 둘 다 langchain-core를 필요로 합니다','openai를 SDK 칸에 둔 것은 제 분류입니다. 4번에서 본 것처럼 스스로는 library라고도 SDK라고도 적습니다','위쪽 네 패키지는 실행하지 않았습니다. 실제로 호출이 이 순서로 내려가는지는 확인하지 못했습니다')
b+=P('8월 노트에는 이런 줄도 있습니다.','"프레임워크를 파고들면','모두 requests가 나오는가? 아니다."')
b+=TABLE(['위층','의존성에 적힌 HTTP client','확인한 곳'],[
['openai 3.65.0','httpx2','저장소의 pyproject.toml'],
['langchain-core 1.9.1','httpx','저장소의 pyproject.toml'],
['mcp 2.3.0','httpx2','pip show'],
['requests 2.34.2','urllib3','pip show']])
b+=P('**확인한 범위에서는 노트대로였습니다.**','도구마다 기대는 아래층이 달랐습니다.')
b+=P('(직접 적힌 의존성만 봤습니다.','의존성의 의존성까지는','따라가지 않았습니다.)')
b+=HR()
b+=H1('6. 정리')
b+=IMG(14,'금_14_정리카드.png','정리 카드: SDK는 Software Development Kit. SDK는 도구 묶음이다(제작사가 제공하는 툴 모음, 라이브러리는 그 안에 들어갈 수 있는 것 가운데 하나). API는 약속이다(기능과 규칙의 집합, 계약). 내가 부르면 라이브러리, 나를 부르면 프레임워크(오류 메시지에 찍힌 순서로 확인). 위층은 아래층에 기대고 있다(openai, httpx2, httpcore2, h11). 이름표는 섞여 쓰인다')
b+=TABLE(['물음','확인한 것'],[
['SDK의 풀네임은','Software Development Kit, 소프트웨어 개발 키트'],
['SDK의 정의는','특정 플랫폼이나 제품에 맞춰 개발하도록 제작사가 제공하는 도구 묶음. 대부분 API가 들어 있고, 라이브러리도 들어갈 수 있다 (Red Hat)'],
['저수준에서 고수준까지의 흐름은','h11 → httpcore2 → httpx2 → openai → langchain-openai 순서로 위층이 아래층을 필요로 한다. 그 위에 프레임워크 langchain과 langgraph가 있다'],
['노트의 "주도권 차이"는','내 코드가 부르면 라이브러리, 내 코드를 불러 주면 프레임워크 (web.dev). 실행한 오류 메시지에도 그 방향이 찍혔다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','자료로 확인: SDK의 풀네임·정의·구성품·예(Red Hat), API의 정의(MDN), 라이브러리와 프레임워크의 차이(web.dev), unittest의 이름 규칙(Python 문서), 경로 처리 함수가 FastAPI에 의해 호출된다는 점(FastAPI 문서), 패키지가 스스로 붙인 이름과 의존성(저장소와 패키지 설명문)','실행으로 확인: 오류 메시지에 찍힌 호출 순서(내 코드 → statistics), unittest가 열 단계를 거쳐 제 메서드를 부른 것, pip show에 나온 의존성(httpx2 → httpcore2 → h11), 요청 한 줄이 httpx2와 httpcore2를 거친 것, 오류 이름이 층마다 바뀐 것','확인하지 못함: openai·langchain·langgraph·langchain-openai의 실제 동작(설치하지 않음), FastAPI의 실제 호출 경로, Windows에서의 실행, 표준 문서에서의 SDK 정의','제 해석: 약속·부품·묶음·뼈대라는 말, 네 단어를 붙이는 기준이 다르다는 정리, 저수준과 고수준의 뜻풀이, httpx2의 함수 이름을 보고 적은 추론, 노트의 "주도권"을 호출 방향으로 읽은 것')
b+=HR()
b+=H1('알게 된 것')
b+=P('**SDK는 묶음을 가리키는 이름이었습니다.**','무엇에 맞춰 쓰라고 내놓은 도구 한 벌이고,','라이브러리는 그 안에 들어갈 수 있는 구성품이었습니다.')
b+=P('**라이브러리와 프레임워크는','부르는 방향으로 갈렸습니다.**','오류 메시지에 그 방향이 그대로 찍혔습니다.')
b+=P('**고수준은 저수준을 딛고 서 있었습니다.**','코드 한 줄 아래에 여러 패키지가','층층이 놓여 있었습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Red Hat - SDK(소프트웨어 개발 키트, Software Development Kit)란?|https://www.redhat.com/ko/topics/cloud-native-apps/what-is-SDK]]')
b+=P('[[MDN Web Docs 용어 사전 - API|https://developer.mozilla.org/ko/docs/Glossary/API]]')
b+=P('[[MDN Web Docs - HTTP 메시지|https://developer.mozilla.org/ko/docs/Web/HTTP/Guides/Messages]]')
b+=P('[[web.dev - The difference between JavaScript libraries and frameworks|https://web.dev/articles/js-libraries-vs-frameworks]]')
b+=P('[[Python 공식 문서 - unittest — 단위 테스트 프레임워크|https://docs.python.org/ko/3/library/unittest.html]]')
b+=P('[[Python 공식 문서 - statistics — 수학 통계 함수|https://docs.python.org/ko/3/library/statistics.html]]')
b+=P('[[Python 공식 문서 - traceback — 스택 트레이스백 인쇄와 조회|https://docs.python.org/ko/3/library/traceback.html]]')
b+=P('[[Python 공식 문서 - socket — Low-level networking interface|https://docs.python.org/ko/3/library/socket.html]]')
b+=P('[[FastAPI 공식 문서 - 첫걸음|https://fastapi.tiangolo.com/ko/tutorial/first-steps/]]')
b+=P('[[GitHub - openai/openai-python|https://github.com/openai/openai-python]]')
b+=P('[[GitHub - langchain-ai/langchain|https://github.com/langchain-ai/langchain]]')
b+=P('[[GitHub - langchain-ai/langgraph|https://github.com/langchain-ai/langgraph]]')
b+=P('설치된 패키지의 설명문과 pip show:','httpx2, httpcore2, h11, starlette,','mcp, requests, urllib3')
b+=P('#SDK #API #라이브러리 #프레임워크 #SoftwareDevelopmentKit #Python #OpenAI #LangChain #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/fri/2026-12-11_금_SDK란_API_라이브러리_프레임워크_차이.html'))
print('ok')
