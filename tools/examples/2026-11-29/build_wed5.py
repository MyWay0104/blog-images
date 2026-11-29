from lib import *
# 대표 예시: 설치 이름 langchain-openai, import 이름 langchain_openai, 코드 from langchain_openai import ChatOpenAI. 실험용 패키지는 설치 이름 reading-notes-tools, import 이름 rnotes, 실습 폴더 name-lab
T='[AI활용] pip install 이름과 import 이름이 다른 이유: langchain-openai는 왜 langchain_openai로 불러올까'
S_PK='출처: Python Packaging User Guide "Distribution package vs. import package"(packaging.python.org), 2026-11-29 캡처'
S_LC='출처: LangChain 공식 문서 "ChatOpenAI integration"(docs.langchain.com), 2026-11-29 캡처. Installation과 Instantiation을 따로 찍어 이어 붙였습니다'
S_X='샌드박스(리눅스, Python 3.13.18, pip 26.2.2)에서 실제로 실행한 출력을 옮긴 화면. langchain-openai는 설치돼 있지 않은 환경입니다'
S_X2='샌드박스(리눅스, Python 3.13.18)에서 실제로 실행한 출력을 옮긴 화면'
S_X3='샌드박스에서 실제로 실행한 출력 중 일부 줄을 옮긴 화면. 인터넷이 막힌 환경이라 실제로는 오프라인 옵션(--no-index 등)을 붙여 설치했고, 화면에는 옵션을 뺀 명령으로 적었습니다'
b=''
b+=IMG(1,'수_01_썸네일.png','대표 이미지(썸네일)')
b+=P('8월에 같은 모델을 세 가지 방법으로','불러 보는 실습을 했습니다.','그때 예제 파일의 import 줄에서 멈췄습니다.')
b+=CODE('''from langchain_openai import ChatOpenAI''',[('langchain_openai','#74c0fc')])
b+=P('실습 노트에는 이렇게 적혀 있습니다.')
b+=Q('왜 langchain.openai가 아니라 langchain_openai인가?')
b+=P('점이 아니라 언더스코어인 것이 이상해 보였습니다.','게다가 설치할 때는 또 달랐습니다.','`langchain-openai`. 하이픈입니다.')
b+=P('이름 하나에 표기가 세 가지였습니다.','이번에 파이썬 패키징 공식 가이드를 읽고','직접 실행해 보면서 정리했습니다.')
b+=P('결론부터 적으면,','**==설치할 때 쓰는 이름과 import할 때 쓰는 이름은 서로 다른 이름표입니다. 하이픈은 파이썬 코드에서 빼기로 읽혀서 import 이름에 쓸 수 없고, 그래서 langchain-openai는 langchain_openai로 불러옵니다. 점은 "안에 들어 있다"는 뜻이라 따로 설치하는 패키지에는 쓰지 않습니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-11-29','근거: Python Packaging User Guide(packaging.python.org), Python 공식 문서, LangChain 공식 문서','실행 환경: 샌드박스(리눅스), Python 3.13.18, pip 26.2.2. 인터넷 설치가 막힌 환경이라 langchain-openai는 설치하지 않았습니다. 대신 오류를 그대로 재현하고, 설치 이름과 import 이름이 다른 작은 패키지를 직접 만들어 확인했습니다','출발점: 2026-08 실습 노트의 질문 하나')
b+=HR()
b+=H1('1. 헷갈린 지점: 표기가 세 가지')
b+=TABLE(['어디서 봤나','적힌 모양','기호'],[
['`pyproject.toml`의 dependencies, 설치 명령','`langchain-openai`','하이픈'],
['코드의 import 줄','`langchain_openai`','언더스코어'],
['내가 예상한 모양','`langchain.openai`','점']])
b+=P('실습 프로젝트의 `pyproject.toml`에는','이렇게 적혀 있었습니다.')
b+=CODE('''dependencies = [
    "requests",
    "openai",
    "langchain-openai",
]''',[('"langchain-openai"','#ffd43b')])
b+=P('같은 것을 가리키는데 왜 모양이 다른지,','그리고 왜 점은 아닌지.','이 두 가지가 질문이었습니다.')
b+=HR()
b+=H1('2. 이름표가 두 개다')
b+=IMG(2,'수_02_도식_이름이_둘.png','이름이 두 개: 1 설치 — 터미널에서 pip install langchain-openai (배포 패키지 이름, PyPI에 등록된 이름) → 2 내 PC에 놓이는 것 — site-packages 안의 langchain_openai 폴더 (폴더 이름은 만든 사람이 정한다) → 3 사용 — 코드에서 import langchain_openai (import 패키지 이름, 그 폴더의 이름)')
b+=P('**"패키지"라는 말이 두 가지를 가리키고 있었습니다.**')
b+=IMG(3,'수_03_공식문서_두가지_package.png','Python Packaging User Guide: What\'s a distribution package? — 설치할 수 있는 소프트웨어 한 덩어리. pip install pkg나 pyproject.toml의 dependencies = ["pkg"]에서 pkg는 배포 패키지의 이름. What\'s an import package? — 파이썬 모듈. import pkg나 from pkg import func에서 pkg는 import 패키지의 이름. 보통 파일 시스템의 디렉터리',S_PK)
b+=P('파이썬 패키징 가이드는 이렇게 나눕니다.')
b+=TABLE(['이름','가이드의 정의','쓰는 곳'],[
['배포 패키지 (distribution package)','설치할 수 있는 소프트웨어 한 덩어리','`pip install`, `uv add`, `pyproject.toml`의 dependencies'],
['import 패키지 (import package)','파이썬 모듈. 보통 파일 시스템의 디렉터리','코드의 `import`, `from ... import`']])
b+=P('가이드의 문장을 옮기면 이렇습니다.','"**pip install pkg라고 칠 때, pkg는 배포 패키지의 이름이다.**"','"**파이썬 코드에 import pkg라고 쓸 때, pkg는 import 패키지의 이름이다.**"')
b+=P('두 이름의 관계는 이렇게 적혀 있습니다.','"**대부분의 경우 배포 패키지는 같은 이름의 import 패키지 하나를 제공한다. 하지만 이것은 관례일 뿐이다.**"')
b+=P('`pip install numpy` 뒤에','`import numpy`를 쓰는 경우가 많다 보니','이름이 하나처럼 보입니다.','**같은 경우가 많을 뿐, 원래 따로 있는 이름이었습니다.**')
b+=HR()
b+=H1('3. 설치 이름을 그대로 import하면')
b+=IMG(4,'수_04_실행결과_세가지_오류.png','실행 결과 세 가지: ① python -c "import langchain-openai" → SyntaxError: invalid syntax (하이픈 자리에 ^ 표시) ② python -c "import langchain_openai" → ModuleNotFoundError: No module named \'langchain_openai\' ③ python -c "import langchain.openai" → ModuleNotFoundError: No module named \'langchain\'',S_X)
b+=P('세 가지 표기를 그대로 실행해 봤습니다.','오류가 서로 다릅니다.')
b+=TABLE(['적은 것','오류','뜻'],[
['`import langchain-openai`','SyntaxError: invalid syntax','문법이 틀렸다. 파이썬은 `-`를 빼기로 읽는다'],
['`import langchain_openai`','ModuleNotFoundError: No module named \'langchain_openai\'','이름은 맞다. 지금 환경에 설치돼 있지 않을 뿐이다'],
['`import langchain.openai`','ModuleNotFoundError: No module named \'langchain\'','`langchain`부터 찾는다. 그 안의 `openai`를 찾으려는 것이다']])
b+=P('**첫 번째는 이름을 잘못 적은 것이고,**','**두 번째는 이름은 맞는데 설치가 안 된 것입니다.**','오류의 종류만 봐도 어느 쪽인지 알 수 있습니다.')
b+=P('세 번째가 제 질문의 답이었습니다.','점으로 이으면 파이썬은','`langchain`이라는 패키지를 먼저 찾고,','그 안에서 `openai`를 찾습니다.')
b+=IMG(5,'수_05_공식문서_LangChain_설치와_import.png','LangChain 공식 문서 ChatOpenAI integration: Installation — pip install -U langchain-openai (pip / uv 탭). Instantiation — from langchain_openai import ChatOpenAI, llm = ChatOpenAI(model="gpt-5-nano", ...)',S_LC)
b+=P('LangChain 공식 문서도 두 이름을 나눠 씁니다.','설치는 `pip install -U langchain-openai`,','코드는 `from langchain_openai import ChatOpenAI`.')
b+=P('`langchain-openai`는','`langchain` 안의 부품이 아니라','**따로 설치하는 별개의 패키지**입니다.','그래서 점으로 이어지지 않습니다.')
b+=HR()
b+=H1('4. 하이픈, 언더스코어, 점')
b+=IMG(6,'수_06_도식_하이픈_언더스코어_점.png','기호별 비교표: 하이픈은 설치 이름에 쓸 수 있고 import에는 쓸 수 없다(SyntaxError). 언더스코어는 설치 이름에서 하이픈과 같은 것으로 보고 import에서는 단어를 잇는 표준 방법. 점은 설치 이름에서 역시 같은 것으로 보고 import에서는 "안에 들어 있다"는 표시. 설치 이름은 대소문자와 - _ . 의 차이를 무시하고 비교한다')
b+=IMG(7,'수_07_공식문서_이름_비교.png','Python Packaging User Guide: How do distribution package names and import package names compare? — import 패키지는 유효한 파이썬 식별자를 이름으로 써야 하고 언더스코어를 단어 구분자로 쓰며 대소문자를 구분한다. 배포 패키지는 하이픈이나 언더스코어를 쓸 수 있고 점도 포함할 수 있다. 대부분의 경우 대소문자와 - 대 _ 의 차이를 구분하지 않는다. 예: pip install Awesome_Package는 pip install awesome-package와 같다',S_PK)
b+=P('가이드는 두 이름의 규칙이 다르다고 설명합니다.')
b+=TABLE(['','import 패키지 이름','배포 패키지 이름'],[
['규칙','유효한 파이썬 식별자','글자, 숫자, 점, 언더스코어, 하이픈'],
['단어를 잇는 기호','언더스코어 `_`','하이픈 `-`이나 언더스코어 `_`'],
['대소문자','구분한다','구분하지 않는다'],
['`-`와 `_`','다르다 (`-`는 쓸 수 없다)','같은 것으로 본다']])
b+=P('가이드의 예시가 재미있습니다.','"**pip install Awesome_Package는 pip install awesome-package와 같다.**"')
b+=P('설치 이름을 비교할 때 쓰는 규칙은','명세에 코드로 실려 있습니다.','이름 정규화(name normalization)라고 부릅니다.')
b+=CODE('''import re

def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()''',[('re.sub','#74c0fc'),('.lower()','#74c0fc')])
b+=BOX('**줄 단위로 보면**','`import re`: 정규식 모듈을 불러온다','`re.sub(r"[-_.]+", "-", name)`: 이름 안에서 `-`, `_`, `.`가 한 번 이상 이어진 곳을 `-` 하나로 바꾼다','`.lower()`: 전부 소문자로 바꾼다','이 함수를 거친 결과가 같으면 같은 설치 이름이다')
b+=IMG(8,'수_08_실행결과_정규화.png','normalize.py 실행 결과: langchain-openai, langchain_openai, LangChain.OpenAI가 모두 langchain-openai로 바뀐다. version(\'reading-notes-tools\'), version(\'reading_notes_tools\'), version(\'Reading.Notes.Tools\')가 모두 0.1.0을 돌려준다',S_X2)
b+=P('세 가지 표기를 함수에 넣어 봤습니다.','모두 `langchain-openai`가 됩니다.','**설치 이름으로는 셋이 같은 이름입니다.**')
b+=P('아래 세 줄은 설치된 패키지의 버전을 묻는 함수입니다.','표기를 바꿔 물어도 같은 답이 돌아옵니다.','(여기 나오는 `reading-notes-tools`는','6번에서 만든 패키지입니다)')
b+=P('정리하면 이렇습니다.','**설치할 때는 하이픈이든 언더스코어든 통합니다.**','**import할 때는 언더스코어만 됩니다.**')
b+=HR()
b+=H1('5. 이름이 아예 다른 경우')
b+=IMG(9,'수_09_공식문서_이름이_다른_경우.png','Python Packaging User Guide: What are the links between distribution packages and import packages? — 대부분 같은 이름이지만 관례일 뿐이고 PyPI는 두 이름의 관계를 강제하지 않는다. 그래서 import foo를 봤다고 PyPI의 foo를 무턱대고 설치하면 안 된다(의도하지 않은, 악의적일 수도 있는 패키지가 설치될 수 있다). Pillow는 배포 패키지 이름이 Pillow, import 패키지 이름이 PIL. 같은 이름의 import 패키지를 여러 배포 패키지가 제공할 수 있다. attrs는 attrs와 attr 두 import 패키지를 제공한다',S_PK)
b+=P('기호만 다른 것이 아니라','이름 자체가 다른 패키지도 있습니다.','가이드가 드는 예는 Pillow입니다.')
b+=P('"**배포 패키지 이름은 Pillow인데, 제공하는 import 패키지는 PIL이다.**"','이유도 적혀 있습니다.','Pillow는 PIL이라는 라이브러리에서 갈라져 나왔고,','기존 사용자가 쉽게 옮겨 오도록','import 이름을 그대로 뒀다는 것입니다.')
b+=TABLE(['경우','가이드의 설명','예'],[
['이름이 다르다','배포 패키지가 다른 이름의 import 패키지를 제공할 수 있다','Pillow → `PIL`'],
['여럿이 같은 이름을 제공한다','같은 이름의 import 패키지를 여러 배포 패키지가 제공할 수 있다','(7번의 `cv2`)'],
['하나가 여러 개를 제공한다','배포 패키지 하나가 import 패키지 여러 개를 제공할 수 있다','attrs → `attrs`, `attr`']])
b+=P('그리고 괄호 안에 중요한 문장이 하나 있습니다.','"**import foo를 봤다고 PyPI의 foo 패키지를 무턱대고 설치하면 안 된다. 의도하지 않은, 악의적일 수도 있는 패키지가 설치될 수 있다.**"')
b+=P('PyPI는 두 이름의 관계를 강제하지 않습니다.','그래서 **import 이름을 보고 설치 이름을 추측하면 안 됩니다.**')
b+=HR()
b+=H1('6. 직접 만들어 본 실험')
b+=P('말로만 보면 잘 와닿지 않아서','이름이 다른 패키지를 직접 하나 만들었습니다.')
b+=CODE('''[project]
name = "reading-notes-tools"
version = "0.1.0"

[tool.setuptools]
packages = ["rnotes"]''',[('"reading-notes-tools"','#ffd43b'),('"rnotes"','#8ce99a')])
b+=BOX('**줄 단위로 보면** (pyproject.toml의 일부)','`name = "reading-notes-tools"`: 설치 이름. 배포 패키지의 이름이다','`packages = ["rnotes"]`: 이 배포 패키지에 담을 폴더. import 이름이 된다','두 이름을 각각 다른 줄에서 정한다는 것이 핵심입니다. 폴더 `rnotes` 안에는 `hello()` 함수 하나가 든 `__init__.py`를 넣었습니다')
b+=IMG(10,'수_10_실행결과_직접_만든_패키지.png','실험 결과: pip install ./reading-notes-tools → Successfully installed reading-notes-tools-0.1.0. python -c "import reading_notes_tools" → ModuleNotFoundError: No module named \'reading_notes_tools\'. python -c "import rnotes; print(rnotes.hello())" → 독서 노트 도구입니다. pip show -f reading_notes_tools → Name: reading-notes-tools, Files에 rnotes/__init__.py',S_X3)
b+=TABLE(['한 일','결과'],[
['`reading-notes-tools`를 설치','성공'],
['설치 이름을 언더스코어로 바꿔 `import reading_notes_tools`','ModuleNotFoundError'],
['안에 든 폴더 이름으로 `import rnotes`','성공'],
['`pip show -f reading_notes_tools`','설치 이름은 언더스코어로 물어도 찾아 준다. 파일 목록에 `rnotes/__init__.py`가 보인다']])
b+=P('**하이픈을 언더스코어로 바꾸면 import 이름이 된다는 것은','규칙이 아니었습니다.**','`langchain-openai`가 `langchain_openai`인 것은','만든 쪽이 폴더 이름을 그렇게 지었기 때문입니다.')
b+=P('많은 패키지가 그렇게 짓기 때문에 대개 맞을 뿐입니다.')
b+=HR()
b+=H1('7. import 이름에서 설치 이름 찾기')
b+=P('이미 설치된 패키지라면','파이썬에게 직접 물어볼 수 있습니다.','표준 라이브러리의 `packages_distributions()`입니다.')
b+=CODE('''from importlib.metadata import packages_distributions

mapping = packages_distributions()

for import_name in ["PIL", "yaml", "bs4", "sklearn", "dotenv", "dateutil", "cv2", "rnotes"]:
    dists = sorted(set(mapping.get(import_name, [])))
    print(f"import {import_name:<9} <- 설치 이름: {', '.join(dists)}")''',[('packages_distributions','#74c0fc')])
b+=BOX('**줄 단위로 보면**','`from importlib.metadata import packages_distributions`: 표준 라이브러리에서 함수를 가져온다. 따로 설치할 것이 없다 (Python 3.10부터)','`mapping = packages_distributions()`: `{import 이름: [설치 이름, ...]}` 모양의 사전을 받는다','`mapping.get(import_name, [])`: import 이름으로 설치 이름 목록을 꺼낸다. 없으면 빈 목록','`sorted(set(...))`: 중복을 없애고 정렬한다','`print(...)`: 한 줄씩 출력한다')
b+=IMG(11,'수_11_실행결과_이름_찾기.png','find_names.py 실행 결과: import PIL ← pillow, import yaml ← PyYAML, import bs4 ← beautifulsoup4, import sklearn ← scikit-learn, import dotenv ← python-dotenv, import dateutil ← python-dateutil, import cv2 ← opencv-contrib-python, opencv-python, opencv-python-headless, import rnotes ← reading-notes-tools',S_X2)
b+=P('샌드박스에 깔려 있던 패키지들로 돌린 결과입니다.')
b+=TABLE(['코드에 쓰는 이름','설치할 때 쓰는 이름'],[
['`import PIL`','pillow'],
['`import yaml`','PyYAML'],
['`import bs4`','beautifulsoup4'],
['`import sklearn`','scikit-learn'],
['`import dotenv`','python-dotenv'],
['`import cv2`','opencv-python 등 세 가지']])
b+=P('`cv2`는 설치 이름이 세 개 나왔습니다.','5번에서 본 "여럿이 같은 이름을 제공하는" 경우입니다.')
b+=BOX('**이 방법의 한계**','이미 설치된 패키지에만 쓸 수 있습니다. 설치하기 전에는 그 패키지의 공식 문서에 적힌 설치 명령을 봅니다','Python 공식 문서에는 "일부 editable 설치는 최상위 이름을 제공하지 않아, 그런 설치에는 이 함수를 믿을 수 없다"는 주의가 있습니다')
b+=HR()
b+=H1('8. ModuleNotFoundError가 났을 때')
b+=TABLE(['순서','확인할 것','방법'],[
['1','오류에 적힌 것은 import 이름이다','`No module named \'PIL\'`의 PIL은 설치 이름이 아닐 수 있다'],
['2','설치 이름을 찾는다','그 패키지의 공식 문서에서 설치 명령을 본다. 추측해서 설치하지 않는다'],
['3','지금 환경에 설치돼 있는지 본다','`pip show 설치이름` 또는 `uv pip list`'],
['4','실행한 파이썬이 그 환경의 것인지 본다','`python -c "import sys; print(sys.executable)"`'],
['5','오류가 SyntaxError라면','설치와 무관하다. import 줄에 하이픈을 적지 않았는지 본다']])
b+=HR()
b+=H1('9. 정리')
b+=IMG(12,'수_12_정리카드.png','정리 카드: 설치 이름과 import 이름은 별개다(pip install pillow → import PIL), 하이픈은 import에 쓸 수 없다(langchain-openai → langchain_openai), 점은 "안에 있다"는 뜻이다, 모르면 추측하지 말고 확인한다(pip show -f, packages_distributions())')
b+=TABLE(['헷갈리기 쉬운 생각','확인한 것'],[
['설치한 이름과 import하는 이름은 같은 이름이다','배포 패키지 이름과 import 패키지 이름은 따로 있다. 같은 경우가 많을 뿐이다'],
['(8월의 제 질문) `langchain`의 일부라면 `langchain.openai`여야 하지 않나','`langchain-openai`는 따로 설치하는 별개 패키지다. 점은 "그 안에 있다"는 뜻이라 맞지 않는다'],
['하이픈과 언더스코어는 다른 이름이다','설치 이름에서는 같은 것으로 본다. import 이름에서는 하이픈을 쓸 수 없다'],
['하이픈을 언더스코어로 바꾸면 import 이름이 된다','대개 맞지만 규칙은 아니다. import 이름은 만든 쪽이 정한다 (Pillow → PIL)']])
b+=BOX('**확인된 것과 확인되지 않은 것**','확인됨(공식 가이드·문서): 배포 패키지와 import 패키지의 정의, 이름 규칙의 차이, 이름 정규화 코드, Pillow와 attrs의 예, LangChain의 설치 명령과 import 줄, `packages_distributions()`의 설명','확인됨(직접 실행): 세 가지 표기의 오류, 정규화 결과, 직접 만든 패키지의 설치와 import, 설치된 패키지의 이름 대응','확인하지 못함: 이번 환경에는 langchain-openai를 설치하지 못했습니다. `from langchain_openai import ChatOpenAI`가 성공하는 화면은 없습니다')
b+=HR()
b+=H1('알게 된 것')
b+=P('**"패키지"라는 한 단어가 두 가지를 가리키고 있었습니다.**','설치하는 덩어리와, 코드에서 부르는 폴더.','이름표도 각각 따로 붙어 있었습니다.')
b+=P('**오류의 종류가 힌트였습니다.**','SyntaxError면 적은 모양이 틀린 것이고,','ModuleNotFoundError면','그 이름의 모듈이 지금 환경에 없는 것입니다.')
b+=P('**그리고 이름을 추측해서 설치하지 않기로 했습니다.**','import 이름과 같은 이름의 패키지가','내가 찾는 그 패키지라는 보장은 없습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Python Packaging User Guide - Distribution package vs. import package|https://packaging.python.org/en/latest/discussions/distribution-package-vs-import-package/]]')
b+=P('[[Python Packaging User Guide - Names and normalization|https://packaging.python.org/en/latest/specifications/name-normalization/]]')
b+=P('[[Python 공식 문서 - importlib.metadata (packages_distributions)|https://docs.python.org/3/library/importlib.metadata.html#importlib.metadata.packages_distributions]]')
b+=P('[[LangChain 공식 문서 - ChatOpenAI integration|https://docs.langchain.com/oss/python/integrations/chat/openai]]')
b+=P('#Python #pip #import #ModuleNotFoundError #LangChain #langchain_openai #패키지 #PyPI #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/wed/2026-12-02_수_pip_설치이름_vs_import이름.html'))
print('ok')
