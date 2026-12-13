from lib import *
# 대표 예시: 폴더 reading-notes-py. 쪽수 합계 함수가 든 notes.py, 그것을 불러 쓰는 report.py, 패키지 폴더 notes_tool(__init__.py, __main__.py, core.py). uv init 예시의 프로젝트 이름은 reading-notes
T='[AI활용] Python if __name__ == "__main__" 뜻: __init__.py·__main__.py와의 차이'
S_MAIN='출처: Python 공식 문서 "__main__ — 최상위 코드 환경"(docs.python.org/ko/3/library/__main__.html), 2026-12-13 캡처'
S_TUT='출처: Python 공식 문서 자습서 "6. 모듈"(docs.python.org/ko/3/tutorial/modules.html), 2026-12-13 캡처'
S_RUN='리눅스 환경의 Python 3.13.18에서 실제로 실행한 명령과 출력을 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
S_UV='리눅스 환경의 uv 0.11.32와 Python 3.13.18에서 실제로 실행한 명령과 출력을 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
b=''
b+=IMG(1,'월_01_썸네일.png','대표 이미지(썸네일)')
b+=P('실습 파일 세 개의 맨 아래에','똑같은 줄이 붙어 있었습니다.')
b+=CODE('''if __name__ == "__main__":''',[('__name__','#ffd43b'),('"__main__"','#8ce99a')])
b+=P('그래서 이렇게 물어본 적이 있습니다.')
b+=Q('`__name__`, `"__main__"`, `main.py`, `__init__.py`, `__main__.py`의 차이는?')
b+=P('그때 LLM에게 받은 설명을','노트에 적어 뒀는데,','"검토 필요" 표시가 붙어 있었습니다.')
b+=P('이번에 Python 공식 문서를 읽고','직접 실행해서 확인했습니다.','노트와 다른 곳이 있었습니다.')
b+=P('결론부터 적으면,','**==`__name__`은 파이썬이 모듈마다 넣어 주는 변수입니다. 파일을 직접 실행하면 그 값이 "__main__"이 되고, 다른 파일이 import하면 파일 이름이 됩니다. 그래서 `if __name__ {==} "__main__":` 아래는 직접 실행했을 때만 돕니다. main.py는 사람이 붙인 이름일 뿐이고, `__init__.py`는 폴더를 패키지로 만드는 파일, `__main__.py`는 패키지를 `python -m`으로 실행할 때 시작하는 파일입니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-13','대상: Python 3.13.18(실행), uv 0.11.32(실행), Python 공식 문서 한국어판(캡처한 날 3.15.3 화면)','근거: Python 공식 문서의 "`__main__` — 최상위 코드 환경", 자습서 "6. 모듈", "임포트 시스템", "명령 줄과 환경", "http.server"','제 기록: 2026-08 실습 노트의 질문 하나와, 그때 LLM에게 받아 적어 둔 설명입니다. 노트에는 "검토 필요" 표시가 붙어 있습니다','실행 화면: 리눅스 환경에서 실제로 실행한 명령과 출력을 옮겨 그린 것입니다. 명령 이름이 `python3`인 것은 그 때문입니다. Windows에서는 확인하지 않았습니다','예제 이름: 실습 때의 파일 대신, 독서 노트의 쪽수를 더하는 `notes.py`로 바꿔 설명합니다')
b+=HR()
b+=H1('1. 이름이 닮은 다섯 가지')
b+=IMG(2,'월_02_도식_이름이_닮은_다섯_가지.png','이름이 닮은 다섯 가지. 변수와 값: __name__은 파이썬이 모듈마다 넣어 주는 변수, "__main__"은 직접 실행한 모듈의 __name__에 들어가는 문자열. 파일 이름: main.py는 그냥 파일 이름, __init__.py는 패키지 표시, __main__.py는 패키지의 시작 파일. 다섯 가운데 넷은 파이썬이 뜻을 정해 둔 이름이고 main.py만 사람이 붙인 이름이다')
b+=P('질문에 나온 다섯 가지를','성격별로 나누면 이렇습니다.')
b+=TABLE(['이름','정체','누가 정했나'],[
['`__name__`','변수','파이썬'],
['`"__main__"`','그 변수에 들어가는 값 가운데 하나','파이썬'],
['`main.py`','파일 이름','사람'],
['`__init__.py`','파일 이름','파이썬'],
['`__main__.py`','파일 이름','파이썬']])
b+=P('**변수 하나, 값 하나, 파일 이름 셋입니다.**','아래에서 하나씩 실행해 봅니다.')
b+=HR()
b+=H1('2. `__name__`은 파이썬이 넣어 준다')
b+=IMG(3,'월_03_Python문서_name이_main이_될_때.png','Python 공식 문서 "__main__ — 최상위 코드 환경"의 "__name__ == \'__main__\'" 절. 파이썬 모듈이나 패키지가 임포트 되면, __name__ 은 해당 모듈의 이름으로 설정됩니다. 보통, 이름은 .py 확장자를 제외한 파이썬 파일 자체의 이름입니다. 그러나 모듈이 최상위 코드 환경에서 실행될 경우, __name__ 은 문자열 __main__ 으로 설정됩니다',S_MAIN)
b+=P('Python 문서의 설명입니다.')
b+=P('모듈이 import되면 `__name__`은','그 모듈의 이름이 됩니다.','보통은 `.py`를 뺀 파일 이름입니다.')
b+=P('"**모듈이 최상위 코드 환경에서 실행될 경우,','`__name__` 은 문자열 `__main__` 으로','설정됩니다.**"')
b+=P('최상위 코드 환경은','실행을 시작하는 첫 번째 모듈을 가리킵니다.','터미널에서 직접 실행한 파일이 여기에 듭니다.')
b+=P('여기서 모듈은 `.py` 파일 하나입니다.','자습서는 "파이썬 정의와 문장들을','담고 있는 파일"이라고 적습니다.')
b+=HR()
b+=H1('3. 실행으로 확인: 직접 실행과 import')
b+=P('파일 두 개를 만들었습니다.','독서 노트의 쪽수를 더하는 `notes.py`와,','그 함수를 불러 쓰는 `report.py`입니다.')
b+=CODE('''def total_pages(pages):
    return sum(pages)


print("notes.py 실행 중, __name__ =", __name__)
print("확인용 합계:", total_pages([100, 200, 300]))''',[('__name__','#ffd43b')])
b+=BOX('**줄 단위로 보면** (파일 이름 `notes.py`)','1~2번째 줄 `def total_pages(pages)`: 쪽수 목록을 받아 합계를 돌려주는 함수','5번째 줄 `print(..., __name__)`: 이 파일의 `__name__`에 무엇이 들어 있는지 출력한다. `__name__`은 어디에서도 만든 적이 없는데 쓸 수 있다','6번째 줄 `print("확인용 합계:", ...)`: 함수가 잘 도는지 보려고 넣어 둔 확인용 코드')
b+=CODE('''import notes

print("report.py 실행 중, __name__ =", __name__)
print("이번 달 합계:", notes.total_pages([120, 80]))''',[('import notes','#8ce99a')])
b+=BOX('**줄 단위로 보면** (파일 이름 `report.py`)','1번째 줄 `import notes`: 같은 폴더의 `notes.py`를 불러온다','3번째 줄: 이 파일의 `__name__`을 출력한다','4번째 줄 `notes.total_pages([120, 80])`: `notes.py`의 함수를 가져다 쓴다')
b+=IMG(4,'월_04_터미널_직접_실행과_import.png','python3 notes.py 결과: "notes.py 실행 중, __name__ = __main__", "확인용 합계: 600". python3 report.py 결과: "notes.py 실행 중, __name__ = notes", "확인용 합계: 600", "report.py 실행 중, __name__ = __main__", "이번 달 합계: 200"',S_RUN)
b+=TABLE(['실행한 것','`notes.py` 안의 `__name__`'],[
['`python3 notes.py` (직접 실행)','`__main__`'],
['`python3 report.py` (import됨)','`notes`']])
b+=P('**같은 파일인데 `__name__`이 달라졌습니다.**','직접 실행하면 `__main__`,','불려 오면 파일 이름입니다.')
b+=P('문제도 하나 보입니다.','`report.py`를 실행했는데','"확인용 합계: 600"이 같이 찍혔습니다.')
b+=P('모듈 안의 문장은','그 모듈을 처음 불러올 때 실행됩니다.','자습서 6.1에 적힌 동작입니다.')
b+=P('함수만 빌려 쓰려 했는데','확인용 코드까지 따라온 셈입니다.')
b+=HR()
b+=H1('4. 한 줄로 구역을 나눈다')
b+=IMG(5,'월_05_Python문서_모듈을_스크립트로_실행하기.png','Python 자습서 "6.1.1. 모듈을 스크립트로 실행하기". 여러분이 파이썬 모듈을 python fibo.py <arguments>로 실행하면 모듈에 있는 코드는, 그것을 임포트할 때처럼 실행됩니다. 하지만 __name__ 은 "__main__" 로 설정됩니다. 이 코드를 모듈의 끝에 붙여서 if __name__ == "__main__": ... 모듈이 임포트될 때, 코드는 실행되지 않습니다',S_TUT)
b+=P('Python 자습서에','바로 이 상황이 나옵니다.')
b+=P('직접 실행하면 `__name__`이','`"__main__"`으로 설정되니,','그때만 돌릴 코드를 `if` 아래에 두는 방법입니다.')
b+=CODE('''def total_pages(pages):
    return sum(pages)


if __name__ == "__main__":
    print("확인용 합계:", total_pages([100, 200, 300]))''',[('if __name__ == "__main__":','#ffd43b')])
b+=BOX('**줄 단위로 보면** (고친 `notes.py`)','5번째 줄 `if __name__ {==} "__main__":`: 이 파일의 `__name__`이 `"__main__"`인지, 곧 직접 실행됐는지 묻는다','6번째 줄: 직접 실행됐을 때만 도는 확인용 코드. 들여쓰기로 `if` 아래에 둔다','`__name__`을 출력하던 줄은 뺐다')
b+=IMG(6,'월_06_터미널_한_줄을_넣은_뒤.png','한 줄을 넣은 뒤. python3 notes.py 결과: "확인용 합계: 600". python3 report.py 결과: "report.py 실행 중, __name__ = __main__", "이번 달 합계: 200"(확인용 합계는 나오지 않는다). python3 -m notes 결과: "확인용 합계: 600". import notes 뒤 notes.__name__ 은 notes',S_RUN)
b+=P('`report.py`를 실행해도','확인용 출력이 더는 나오지 않습니다.')
b+=P('**`if __name__ {==} "__main__":`은','"이 파일을 직접 실행했을 때만"이라는','조건문입니다.**')
b+=P('새로운 문법이 아니라 평범한 `if`입니다.','파이썬이 넣어 준 변수 하나를','문자열과 비교할 뿐입니다.')
b+=P('`python3 -m notes`로 실행해도 같습니다.','`-m`은 모듈을 이름으로 찾아','`__main__`으로 실행하는 옵션입니다.')
b+=P('Python 문서는 한 가지를 더 권합니다.','`if` 아래는 짧게 두고,','할 일은 `main`이라는 함수에 담는 방식입니다.')
b+=HR()
b+=H1('5. main.py는 특별한 이름이 아니다')
b+=P('그 모양을 그대로 만들어 주는','도구가 있습니다.','uv로 새 프로젝트를 만들어 봤습니다.')
b+=IMG(7,'월_07_터미널_uv_init이_만든_main_py.png','uv init reading-notes를 실행하면 README.md, main.py, pyproject.toml이 생긴다. main.py의 내용은 def main(): print("Hello from reading-notes!") 와 if __name__ == "__main__": main(). python3 main.py 결과 "Hello from reading-notes!", cp main.py hello.py 뒤 python3 hello.py 결과도 "Hello from reading-notes!"',S_UV)
b+=P('`uv init`이 만든 `main.py`에','`main` 함수와 그 한 줄이 들어 있습니다.')
b+=P('파일 이름을 `hello.py`로 바꿔도','똑같이 실행됐습니다.')
b+=P('**`main.py`는 파이썬이 정한 이름이 아닙니다.**','uv 같은 도구가 시작 파일에','붙여 주는 이름일 뿐입니다.')
b+=P('헷갈리기 쉬운 점이 하나 있습니다.','`main.py`라는 파일 이름과','`"__main__"`이라는 값은 관계가 없습니다.')
b+=TABLE(['한 일','그 파일의 `__name__`'],[
['`hello.py`를 직접 실행','`"__main__"` (그래서 `if` 아래가 돌았다)'],
['`main.py`를 다른 곳에서 import','`"main"`']])
b+=HR()
b+=H1('6. `__init__.py`: 폴더를 패키지로')
b+=P('이번에는 파일이 아니라 폴더입니다.','함수를 `notes_tool`이라는','폴더로 옮겼습니다.')
b+=CODE('''notes_tool/
    __init__.py
    __main__.py
    core.py''',[('__init__.py','#ffd43b'),('__main__.py','#8ce99a')])
b+=BOX('**파일마다 든 것**','`core.py`: 쪽수를 더하는 함수 `total_pages`','`__init__.py`: `print("__init__.py 실행, __name__ =", __name__)` 한 줄','`__main__.py`: `core.py`의 함수를 불러 합계를 출력한다. 7번에서 본다')
b+=IMG(8,'월_08_Python문서_패키지와_init_py.png','Python 자습서 "6.4. 패키지". sound/ 패키지의 폴더 구조 예시와 설명: 파이썬이 디렉터리를 패키지로 취급하게 만들기 위해서 __init__.py 파일이 필요합니다 (비교적 고급 기능인 이름 공간 패키지를 사용하지 않는다면). 가장 간단한 경우, __init__.py 는 그냥 빈 파일일 수 있지만, 패키지의 초기화 코드를 실행하거나 __all__ 변수를 설정할 수 있습니다',S_TUT)
b+=P('Python 자습서의 문장입니다.')
b+=P('"**파이썬이 디렉터리를 패키지로 취급하게','만들기 위해서 `__init__.py` 파일이','필요합니다**"')
b+=P('괄호 안에 단서가 붙어 있습니다.','"이름 공간 패키지를 사용하지 않는다면"','이라는 단서입니다.')
b+=IMG(9,'월_09_터미널_init_py가_있을_때와_없을_때.png','__init__.py가 있을 때: import notes_tool을 하면 "__init__.py 실행, __name__ = notes_tool"이 찍히고 print(notes_tool)은 <module \'notes_tool\' from \'.../notes_tool/__init__.py\'>. __init__.py를 빼면: print(notes_tool)은 <module \'notes_tool\' (namespace) from [...]>이고, from notes_tool.core import total_pages는 그대로 동작해 3을 출력한다',S_RUN)
b+=TABLE(['','`__init__.py`가 있을 때','없을 때'],[
['import','된다. `__init__.py`가 먼저 실행된다','된다. 먼저 실행되는 파일은 없다'],
['`print(notes_tool)`','`from \'.../notes_tool/__init__.py\'`','`(namespace)`'],
['Python 문서의 이름','정규 패키지','이름 공간 패키지']])
b+=P('**없어도 import는 됐습니다.**','다만 종류가 다른 패키지가 됩니다.')
b+=P('노트에는 `__init__.py`가','"파이썬 3.3부터는 없어도" 된다고 적어 뒀습니다.','반만 맞는 설명이었습니다.')
b+=P('Python 문서는 패키지를 둘로 나눕니다.','`__init__.py`가 있는 **정규 패키지**와,','없는 **이름 공간 패키지**입니다.')
b+=P('이름 공간 패키지는','여러 위치에 흩어진 폴더를','한 패키지로 묶는 데 쓰는 기능입니다.')
b+=P('자습서는 이것을','"비교적 고급 기능"이라고 부릅니다.','보통의 패키지에는 `__init__.py`를 둡니다.')
b+=HR()
b+=H1('7. `__main__.py`: 패키지를 통째로 실행')
b+=IMG(10,'월_10_Python문서_패키지의_main_py.png','Python 공식 문서 "파이썬 패키지의 __main__.py". bandclass 패키지 예시(__init__.py, __main__.py, student.py)와 설명: -m 플래그를 사용해 명령줄에서 패키지 자체를 직접 호출하면, __main__.py 가 실행됩니다. 예: python -m bandclass',S_MAIN)
b+=P('"**`-m` 플래그를 사용해 명령줄에서','패키지 자체를 직접 호출하면,','`__main__.py` 가 실행됩니다.**"')
b+=P('`notes_tool/__main__.py`에는','이렇게 적었습니다.')
b+=CODE('''from .core import total_pages

print("__main__.py 실행, __name__ =", __name__)
print("합계:", total_pages([100, 200, 300]))''',[('from .core import total_pages','#8ce99a')])
b+=BOX('**줄 단위로 보면** (파일 이름 `notes_tool/__main__.py`)','1번째 줄 `from .core import total_pages`: 같은 패키지 안의 `core.py`에서 함수를 가져온다. 앞의 점은 "이 패키지 안"이라는 뜻이고, Python 문서는 상대 임포트라고 부른다','3번째 줄: 이 파일의 `__name__`을 출력한다','4번째 줄: 합계를 출력한다')
b+=IMG(11,'월_11_터미널_패키지를_통째로_실행.png','python3 -m notes_tool 결과: "__init__.py 실행, __name__ = notes_tool", "__main__.py 실행, __name__ = __main__", "합계: 600". python3 -c "import notes_tool" 결과: "__init__.py 실행, __name__ = notes_tool"만. __main__.py를 빼고 python3 -m notes_tool을 실행하면 "No module named notes_tool.__main__; \'notes_tool\' is a package and cannot be directly executed"',S_RUN)
b+=TABLE(['실행한 것','실행된 파일'],[
['`python3 -m notes_tool`','`__init__.py` 다음에 `__main__.py`'],
['`import notes_tool`','`__init__.py`만'],
['`__main__.py`를 빼고 `python3 -m notes_tool`','`__init__.py`만 실행되고 오류로 끝난다']])
b+=P('**`__main__.py`는 패키지를','프로그램처럼 실행할 때의 시작 파일입니다.**','그 안에서 `__name__`은 `"__main__"`이었습니다.')
b+=BOX('**이 오류가 보이면**','`No module named notes_tool.__main__; \'notes_tool\' is a package and cannot be directly executed`','패키지는 찾았는데 그 안에 `__main__.py`가 없다는 뜻입니다')
b+=HR()
b+=H1('8. 노트와 달랐던 곳: python -m http.server')
b+=P('노트에는 `__main__.py` 설명 끝에','이런 문장이 있었습니다.')
b+=P('"`python -m http.server` 같은 명령이','동작하는 원리가 이것입니다."')
b+=P('확인해 보니 사실과 달랐습니다.')
b+=IMG(12,'월_12_터미널_http_server와_venv.png','http.server.__file__은 /usr/local/lib/python3.13/http/server.py. http 폴더에는 __init__.py, client.py, cookiejar.py, cookies.py, server.py가 있고 __main__.py는 없다. server.py의 1309번째 줄에 if __name__ == \'__main__\': 이 있다. python3 -m http는 "No module named http.__main__" 오류로 끝난다. venv 폴더에는 __init__.py, __main__.py, scripts가 있다',S_RUN)
b+=TABLE(['','`http.server`','`venv`'],[
['정체','`http` 패키지 안의 파일 하나(`server.py`)','폴더(패키지)'],
['`__main__.py`','`http` 폴더에 없다','있다'],
['`-m`으로 실행하면','`server.py`가 실행되고, 맨 아래의 `if` 아래가 돈다','`venv/__main__.py`가 실행된다']])
b+=P('**`http.server`는 `__main__.py`가 아니라,','4번에서 본 그 한 줄로 동작합니다.**')
b+=P('`python3 -m http`라고만 치면','`__main__.py`가 없다는 오류가 났습니다.')
b+=P('`__main__.py`의 예로는','Python 문서가 `venv`를 듭니다.','`python -m venv`가 그 경우입니다.')
b+=P('그래서 `-m` 뒤에는','두 가지가 올 수 있습니다.')
b+=TABLE(['`-m` 뒤에 온 것','실행되는 것','예'],[
['모듈 (파일 하나)','그 파일. `__name__`은 `"__main__"`','`python -m http.server`, `python -m timeit`'],
['패키지 (폴더)','그 안의 `__main__.py`','`python -m venv`, `python -m pip`']])
b+=BOX('**확인 범위**','`http.server`와 `venv`는 파일 구성과 오류 메시지로 확인했습니다. `server.py` 안에서 `__name__`을 직접 출력해 보지는 않았고, 그 부분은 Python 문서의 `-m` 설명을 따랐습니다','줄 번호 1309는 Python 3.13.18의 것입니다. 버전이 다르면 달라집니다','`timeit`은 파일 하나(`timeit.py`)이고 `pip` 폴더에는 `__main__.py`가 있는 것을 확인했습니다')
b+=HR()
b+=H1('9. 정리')
b+=IMG(13,'월_13_도식_명령마다_실행되는_것.png','명령마다 실행되는 파일과 그 파일의 __name__. python3 notes.py: notes.py, "__main__". import notes: notes.py(if 아래는 건너뜀), "notes". python3 -m notes: notes.py, "__main__". import notes_tool: notes_tool/__init__.py, "notes_tool". python3 -m notes_tool: __init__.py 다음에 __main__.py, "notes_tool" 다음 "__main__". python3 -m http.server: http/server.py, "__main__". python3 -m venv: venv/__main__.py, "__main__"')
b+=IMG(14,'월_14_정리카드.png','정리 카드: __name__은 파이썬이 넣어 준다(직접 실행한 파일에서는 "__main__", import된 파일에서는 확장자를 뺀 파일 이름). 그 한 줄은 구역을 나눈다(직접 실행했을 때만 돈다). main.py는 그냥 이름이다(__init__.py는 정규 패키지 표시, __main__.py는 -m으로 실행할 때의 시작 파일). -m 뒤에는 두 가지가 올 수 있다(모듈이면 그 파일, 패키지면 __main__.py)')
b+=TABLE(['노트에 적어 둔 것','확인한 결과'],[
['`__name__`은 파이썬이 자동으로 넣어 주는 변수다','맞음'],
['직접 실행하면 `"__main__"`, import하면 파일 이름이 들어간다','맞음. 패키지 안의 파일이면 패키지 이름도 앞에 붙는다(문서)'],
['`main.py`는 관례적인 이름일 뿐이다','맞음. 이름을 바꿔도 똑같이 실행됐다'],
['`__init__.py`는 3.3부터 없어도 된다','반만 맞음. 없으면 이름 공간 패키지라는 다른 종류가 된다'],
['`python -m http.server`는 `__main__.py`로 동작한다','틀림. `http.server`는 파일 하나짜리 모듈이고, `__main__.py`의 예는 `venv`다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','문서로 확인: `__name__`이 설정되는 규칙, 최상위 코드 환경의 뜻, `if __name__ {==} "__main__":` 관용구와 `main` 함수 권고, `__init__.py`와 두 종류의 패키지, `-m` 옵션과 `__main__.py`, `venv` 예시','실행으로 확인: 직접 실행과 import에서 달라지는 `__name__`, 한 줄을 넣기 전과 후의 출력, `uv init`이 만든 `main.py`와 이름을 바꾼 실행, `__init__.py`가 있을 때와 없을 때, `python3 -m notes_tool`의 실행 순서와 `__main__.py`가 없을 때의 오류, `http`와 `venv` 폴더의 파일 구성','확인하지 못함: Windows에서의 실행(명령 이름이 다를 수 있습니다), VS Code의 실행 버튼으로 돌렸을 때, zip 파일 안의 `__main__.py`','제 해석: 다섯 이름을 "변수, 값, 파일 이름 셋"으로 나눈 것')
b+=HR()
b+=H1('알게 된 것')
b+=P('**`__name__`은 이 파일이','어떤 자격으로 실행되고 있는지','알려 주는 이름표였습니다.**')
b+=P('직접 실행됐으면 `"__main__"`,','불려 왔으면 자기 파일 이름입니다.')
b+=P('**밑줄 두 개가 붙었다고','다 같은 것이 아니었습니다.**','변수도 있고 값도 있고 파일 이름도 있었습니다.')
b+=P('**적어 둔 설명도','한 번은 실행해 볼 만했습니다.**')
b+=P('다섯 줄 가운데 한 줄은 틀렸고,','한 줄은 반만 맞았습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Python 공식 문서 - __main__ — 최상위 코드 환경|https://docs.python.org/ko/3/library/__main__.html]]')
b+=P('[[Python 자습서 - 6. 모듈|https://docs.python.org/ko/3/tutorial/modules.html]]')
b+=P('[[Python 언어 레퍼런스 - 5. 임포트 시스템|https://docs.python.org/ko/3/reference/import.html]]')
b+=P('[[Python 공식 문서 - 1. 명령 줄과 환경|https://docs.python.org/ko/3/using/cmdline.html]]')
b+=P('[[Python 공식 문서 - http.server — HTTP 서버|https://docs.python.org/ko/3/library/http.server.html]]')
b+=P('#Python #파이썬 #__main__ #__init__ #파이썬모듈 #파이썬패키지 #파이썬기초 #uv #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/mon/2026-12-14_월_Python_name_main_뜻.html'))
print('ok')
