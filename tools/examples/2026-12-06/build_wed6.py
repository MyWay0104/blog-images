from lib import *
# 대표 예시: 독서 노트 서버 이미지 reading-notes:1.0. 실행 파일 notes-server 하나를 담았고, 컨테이너 이름은 notes(8000), notes2(8001), notes-local(8002)
T='[AI활용] Docker란? Dockerfile·이미지·컨테이너 차이'
S_FD='출처: FastAPI 공식 문서 "컨테이너의 FastAPI - 도커"(fastapi.tiangolo.com/ko/deployment/docker/), 2026-12-06 캡처'
S_DL='출처: Docker 공식 문서 Docker Learn "What is a container?"(docs.docker.com/learn/content/what-is-a-container/), 2026-12-06 캡처'
S_DF='출처: Docker 공식 문서 Docker Learn "Write your first Dockerfile"(docs.docker.com/learn/content/write-your-first-dockerfile/), 2026-12-06 캡처'
S_DR='출처: Docker 공식 문서 "Alternative container runtimes"(docs.docker.com/engine/daemon/alternative-runtimes/), 2026-12-06 캡처'
S_RUN='리눅스 환경의 Docker Engine 29.9.3에서 실제로 실행한 명령과 출력을 옮겨 그린 화면입니다 (재구성, 실제 캡처 아님)'
S_IO='왼쪽은 컨테이너 안의 프로그램이 돌려준 실제 응답, 오른쪽은 호스트에서 실행한 명령의 실제 출력입니다. 줄바꿈과 열을 줄여 옮겨 그렸습니다 (재구성, 실제 캡처 아님)'
S_RT='위쪽 그림은 Docker 공식 문서의 설명을 옮긴 것이고, 아래쪽은 실제 프로세스 목록과 docker info 출력입니다 (재구성, 실제 캡처 아님)'
b=''
b+=IMG(1,'수_01_썸네일.png','대표 이미지(썸네일)')
b+=P('AI와 웹 서버 이야기를 하다가','질문이 하나 더 이어졌습니다.')
b+=Q('그럼 도커 같은 건 머야')
b+=P('포장하는 도구라는 답을 듣고','이렇게 되물었습니다.')
b+=Q('그럼 실제로 웹서버를 도커 형태로 포장한 걸 읽어서 서버를 띄워주는 프로그램은 뭐라고 부르지?')
b+=P('두 질문의 답을','공식 문서와 실제 실행으로 확인했습니다.')
b+=P('결론부터 적으면,','**==Docker는 서버가 아니라, 프로그램과 실행에 필요한 것을 한 묶음(이미지)으로 만들고 그 묶음을 격리된 프로세스(컨테이너)로 실행해 주는 도구입니다. 만드는 방법을 적은 파일이 Dockerfile입니다. 묶음을 받아 실제로 띄우는 프로그램은 컨테이너 런타임이라고 부르고, Docker에서는 Docker Engine이 containerd와 runc에게 그 일을 맡깁니다.==**')
b+=BOX('**이 글의 기준**','확인 날짜: 2026-12-06','대상: Docker Engine 29.9.3 (containerd v2.4.2, runc 1.5.3), 리눅스','근거: Docker 공식 문서(docs.docker.com), FastAPI 공식 문서(한국어) "컨테이너의 FastAPI - 도커"','제 기록: 위의 질문 두 개입니다','실행 화면: 리눅스 환경에서 Docker Engine으로 실제 실행한 결과입니다. 이 환경에서는 Docker Hub에 접속할 수 없어 Python 같은 기반 이미지를 내려받지 못했습니다. 그래서 실행 파일 하나만 담은 가장 작은 이미지로 확인했고, Python 앱용 Dockerfile은 FastAPI 공식 문서의 예제를 읽고 설명만 했습니다','사용 후기가 아니라 공식 자료와 실행 결과를 맞춰 본 글입니다')
b+=HR()
b+=H1('1. Docker는 서버가 아니다')
b+=P('FastAPI 문서에','Docker를 소개하는 한 줄이 있습니다.')
b+=P('"**Docker는 컨테이너 이미지와 컨테이너를','생성하고 관리하는 주요 도구 중 하나입니다.**"')
b+=P('서버가 아니라 **도구**입니다.','무엇을 만들고 관리하는지를 알려면','단어 셋을 구분해야 합니다.')
b+=TABLE(['단어','한 줄 뜻','공식 문서의 설명'],[
['Dockerfile','만드는 방법을 적은 글 파일','지시어를 위에서 아래로 적은 일반 텍스트 파일. Docker가 이것을 읽어 이미지를 만든다 (Docker 문서)'],
['이미지','만들어진 묶음','컨테이너가 시작하는 데 필요한 모든 것의 묶음. 실행 중인 것이 아니라 패키징된 파일과 메타데이터다 (Docker 문서, FastAPI 문서)'],
['컨테이너','실행 중인 것','격리된 채로 도는 평범한 프로세스. 이미지의 실제 실행 인스턴스다 (Docker 문서, FastAPI 문서)']])
b+=IMG(2,'수_02_FastAPI문서_컨테이너_이미지란.png','FastAPI 문서 "컨테이너 이미지란": 컨테이너는 컨테이너 이미지에서 실행된다. 컨테이너 이미지는 모든 파일, 환경 변수, 기본 명령어의 정적 버전이며 패키징된 파일과 메타데이터일 뿐이다. 컨테이너 이미지는 프로그램 파일에, 컨테이너는 프로세스에 비유할 수 있다. 아래 "컨테이너 이미지" 항목: Docker는 컨테이너 이미지와 컨테이너를 생성하고 관리하는 주요 도구 중 하나',S_FD)
b+=P('FastAPI 문서의 비유가 알기 쉽습니다.','"**컨테이너 이미지는 프로그램 파일에,','컨테이너는 프로세스에 비유할 수 있습니다.**"')
b+=P('`main.py`라는 파일과,','그 파일을 실행해서 돌고 있는 프로그램의 관계입니다.')
b+=IMG(3,'수_03_도식_Dockerfile_이미지_컨테이너.png','Dockerfile(만드는 방법을 적은 글 파일: FROM scratch, COPY notes-server /notes-server, EXPOSE 8000, CMD ["/notes-server"])에서 docker build로 이미지(만들어진 묶음, 멈춰 있음)가 만들어지고, docker run으로 컨테이너(실행 중인 격리된 프로세스) notes와 notes2가 시작된다. Docker는 이 세 가지를 만들고 관리하는 도구다')
b+=HR()
b+=H1('2. Dockerfile: 만드는 방법을 적은 파일')
b+=IMG(4,'수_04_Docker문서_Dockerfile이란.png','Docker 문서 "What a Dockerfile is": A Dockerfile is a plain text file, named Dockerfile with no extension. Docker runs the instructions from top to bottom, and the result is an image. 대부분의 Dockerfile이 따르는 세 단계와 지시어 여섯 개(FROM, WORKDIR, COPY, RUN, EXPOSE, CMD)의 표. RUN은 빌드할 때 한 번, CMD는 컨테이너가 시작될 때마다',S_DF)
b+=P('Docker 문서의 정의입니다.')
b+=P('"**Dockerfile은 확장자 없이','Dockerfile이라는 이름을 가진','일반 텍스트 파일이다.**"')
b+=P('"**Docker가 지시어를 위에서 아래로 실행하고,','그 결과가 이미지다.**"')
b+=TABLE(['지시어','Docker 문서의 설명'],[
['`FROM`','바탕으로 삼을 기반 이미지를 고른다. 모든 Dockerfile이 이것으로 시작한다'],
['`WORKDIR`','이후 지시어가 작업할 이미지 안의 폴더를 정한다'],
['`COPY`','프로젝트의 파일을 이미지 안으로 복사한다'],
['`RUN`','빌드하는 동안 명령을 실행한다. 결과가 이미지에 저장된다'],
['`EXPOSE`','앱이 기다리는 포트를 기록한다. 기록일 뿐이고 포트를 열어 주지는 않는다'],
['`CMD`','컨테이너가 시작될 때 실행할 기본 명령을 정한다']])
b+=P('`RUN`과 `CMD`가 헷갈리기 쉽다고','문서가 따로 짚습니다.')
b+=P('`RUN`은 **이미지를 만들 때 한 번**,','`CMD`는 **컨테이너가 시작될 때마다** 실행됩니다.')
b+=H2('Python 앱이라면 이렇게 생겼다')
b+=IMG(5,'수_05_FastAPI문서_Dockerfile.png','FastAPI 문서의 Dockerfile: FROM python:3.14, WORKDIR /code, COPY ./requirements.txt /code/requirements.txt, RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt, COPY ./app /code/app, CMD ["fastapi", "run", "app/main.py", "--port", "80"]. 경고 상자: CMD 지시어는 항상 exec form을 사용해야 한다',S_FD)
b+=CODE('''FROM python:3.14

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

COPY ./app /code/app

CMD ["fastapi", "run", "app/main.py", "--port", "80"]''',[('FROM','#74c0fc'),('WORKDIR','#74c0fc'),('COPY','#74c0fc'),('RUN','#74c0fc'),('CMD','#74c0fc')])
b+=BOX('**줄 단위로 보면**','`FROM python:3.14`: Python이 들어 있는 공식 이미지를 바탕으로 삼는다','`WORKDIR /code`: 이미지 안의 `/code` 폴더에서 작업한다','`COPY ./requirements.txt /code/requirements.txt`: 필요한 패키지 목록 파일을 먼저 복사한다','`RUN pip install ...`: 그 목록대로 패키지를 설치한다. 이미지를 만들 때 한 번 실행된다','`COPY ./app /code/app`: 앱 코드를 복사한다','`CMD ["fastapi", "run", "app/main.py", "--port", "80"]`: 컨테이너가 시작되면 `fastapi run`으로 서버를 켠다')
b+=P('마지막 줄을 보면','서버를 켜는 것은 Docker가 아닙니다.','**이미지 안에 함께 넣어 둔 서버 프로그램**입니다.')
b+=BOX('**이 Dockerfile은 실행하지 못했습니다**','제가 실행한 환경에서는 Docker Hub에 접속할 수 없어 `python:3.14` 같은 기반 이미지를 내려받지 못했습니다','그래서 아래 실습은 기반 이미지 없이 만드는 가장 작은 이미지로 했습니다. 뼈대는 같고, 안에 든 프로그램만 다릅니다')
b+=H2('실습에 쓴 가장 작은 Dockerfile')
b+=CODE('''FROM scratch
COPY notes-server /notes-server
EXPOSE 8000
CMD ["/notes-server"]''',[('FROM','#74c0fc'),('COPY','#74c0fc'),('EXPOSE','#74c0fc'),('CMD','#74c0fc')])
b+=BOX('**줄 단위로 보면**','`FROM scratch`: 아무것도 없는 빈 이미지에서 시작한다. Docker 문서에 따르면 `scratch`는 앱에 필요한 것만 담은 최소 이미지를 만들 때 쓰는 예약된 이름이다','`COPY notes-server /notes-server`: 실행 파일 하나를 이미지의 최상위에 복사한다','`EXPOSE 8000`: 이 프로그램이 8000번 포트에서 기다린다고 적어 둔다','`CMD ["/notes-server"]`: 컨테이너가 시작되면 이 실행 파일을 실행한다','`notes-server`는 `/notes`로 책 목록을, `/whoami`로 자기가 보는 환경을 돌려주는 작은 서버 프로그램입니다. 다른 것에 기대지 않고 혼자 실행되도록 미리 만들어 둔 파일입니다')
b+=HR()
b+=H1('3. 이미지 만들기')
b+=CODE('docker build -t reading-notes:1.0 .',[('-t reading-notes:1.0','#ffd43b')])
b+=BOX('**줄 단위로 보면**','`docker build`: Dockerfile을 읽어 이미지를 만든다','`-t reading-notes:1.0`: 이미지에 이름과 꼬리표(tag)를 붙인다','`.`: 지금 폴더를 빌드에 쓸 재료로 넘긴다. Docker 문서는 이것을 build context라고 부른다')
b+=IMG(6,'수_06_터미널_이미지_만들기.png','docker build -t reading-notes:1.0 . 출력: transferring context 8.41MB, [1/1] COPY notes-server /notes-server, naming to docker.io/library/reading-notes:1.0 done. docker images 출력: reading-notes:1.0, ID 9006023d08a8, DISK USAGE 13.2MB, CONTENT SIZE 4.76MB. docker history 출력: CMD ["/notes-server"] 0B, EXPOSE [8000/tcp] 0B, COPY notes-server /notes-server 8.42MB',S_RUN)
b+=P('`[1/1] COPY`라는 줄이 보입니다.','번호가 붙은 단계는 하나뿐입니다.')
b+=P('Docker 문서에 이유가 나옵니다.','`EXPOSE`와 `CMD`는 파일을 만들지 않고','이미지에 설정만 기록하기 때문입니다.')
b+=P('`docker history`로 이미지를 들여다보면','Dockerfile의 세 줄이 그대로 남아 있습니다.','크기가 있는 것은 `COPY` 한 줄, 8.42MB입니다.')
b+=P('이 시점에는 **아무것도 실행되고 있지 않습니다.**','이미지는 디스크에 놓인 묶음일 뿐입니다.')
b+=HR()
b+=H1('4. 컨테이너 실행하기')
b+=CODE('docker run -d --name notes -p 8000:8000 reading-notes:1.0',[('-p 8000:8000','#ffd43b')])
b+=BOX('**줄 단위로 보면**','`docker run`: 이미지에서 컨테이너를 시작한다','`-d`: 백그라운드에서 실행한다','`--name notes`: 컨테이너에 이름을 붙인다','`-p 8000:8000`: 내 컴퓨터의 8000번 포트를 컨테이너의 8000번 포트에 잇는다. 앞이 내 컴퓨터, 뒤가 컨테이너다','`reading-notes:1.0`: 사용할 이미지')
b+=IMG(7,'수_07_터미널_컨테이너_실행.png','docker run -d --name notes -p 8000:8000 reading-notes:1.0 실행 후 컨테이너 ID 출력. docker ps: 7a54ff3f77f5, reading-notes:1.0, "/notes-server", Up 1 second, 0.0.0.0:8000->8000/tcp, notes. curl -i http://localhost:8000/notes 응답: HTTP/1.1 200 OK, 책 제목 두 개의 JSON. docker logs notes: notes-server listening on 0.0.0.0:8000',S_RUN)
b+=P('`docker ps`에 컨테이너가 한 줄 나타났고,','`curl`로 요청하니 책 목록이 돌아옵니다.')
b+=P('`PORTS` 칸의 `0.0.0.0:8000->8000/tcp`가','`-p`로 이은 포트입니다.')
b+=P('Docker 문서는 여기서 한 번 더 강조합니다.','"**EXPOSE는 이 일을 하지 않았다.','포트를 열어 주는 것은 -p뿐이다.**"')
b+=HR()
b+=H1('5. 이미지 하나, 컨테이너 둘')
b+=P('같은 이미지로 컨테이너를 하나 더 띄웠습니다.','내 컴퓨터 쪽 포트만 8001로 바꿨습니다.')
b+=CODE('docker run -d --name notes2 -p 8001:8000 reading-notes:1.0',[('notes2','#ffd43b'),('8001','#ffd43b')])
b+=IMG(8,'수_08_터미널_이미지_하나_컨테이너_둘.png','docker run -d --name notes2 -p 8001:8000 reading-notes:1.0 실행. docker ps에는 notes2(0.0.0.0:8001->8000/tcp)와 notes(0.0.0.0:8000->8000/tcp) 두 줄. docker images에는 reading-notes:1.0 한 줄',S_RUN)
b+=P('`docker ps`에는 **두 줄**,','`docker images`에는 여전히 **한 줄**입니다.')
b+=P('Docker 문서의 표현 그대로입니다.','"**이미지 하나, 컨테이너 여럿.','컨테이너는 이미지를 복사하지 않고','그 층을 함께 쓴다.**"')
b+=HR()
b+=H1('6. 컨테이너 안에서 본 세상')
b+=IMG(9,'수_09_Docker문서_컨테이너란.png','Docker 문서 "What a container is": A container is an ordinary process on your computer, such as a Node.js server, that runs in isolation. It gets: Its own filesystem, Its own view of the system(its own processes, its own network interfaces, its own hostname), Limits you can set',S_DL)
b+=P('Docker 문서는 컨테이너를 이렇게 정의합니다.','"**컨테이너는 격리된 채로 실행되는,','내 컴퓨터의 평범한 프로세스다.**"')
b+=TABLE(['컨테이너가 갖는 것','Docker 문서의 설명'],[
['자기만의 파일 시스템','시작할 때 가지고 온 파일만 본다. 내 파일을 볼 수 없다'],
['자기만의 시스템 모습','자기 프로세스, 자기 네트워크 인터페이스, 자기 호스트 이름을 본다'],
['정할 수 있는 한도','메모리와 CPU를 얼마나 쓸지 제한할 수 있다']])
b+=P('정말 그런지 확인했습니다.','컨테이너 안의 프로그램에게','"네가 보는 것을 알려 달라"고 요청했습니다.')
b+=IMG(10,'수_10_컨테이너_안과_밖.png','컨테이너 안에서 본 모습(curl http://localhost:8000/whoami): hostname 7a54ff3f77f5, pid 1, processes [1], root 폴더 6개(.dockerenv, dev, etc, notes-server, proc, sys). 컨테이너 밖 호스트에서 본 모습: docker top notes의 PID 4758, hostname vm, ps -e | wc -l 80. 표: 프로그램의 번호 1 대 4758, 보이는 프로세스 하나 대 80줄, 호스트 이름 컨테이너 ID 대 vm, 최상위 폴더 6개 대 27개',S_IO)
b+=P('안에서 본 자기 번호는 **1**입니다.','보이는 프로세스도 자기 하나뿐입니다.')
b+=P('밖에서 `docker top`으로 보면','같은 프로그램이 **4758번**입니다.','호스트의 여러 프로세스 가운데 하나입니다.')
b+=P('최상위 폴더도 다릅니다.','안에는 실행 파일과 기본 폴더 몇 개뿐입니다.','이미지에 넣은 것만 보입니다.')
b+=H2('가상 머신과는 무엇이 다른가')
b+=IMG(11,'수_11_Docker문서_컨테이너와_가상머신.png','Docker 문서 "Containers versus virtual machines": VM은 컴퓨터 한 대를 통째로 흉내 내고 저마다 자기 운영체제와 커널을 부팅한다. 컨테이너는 프로세스이고 그 컴퓨터의 커널을 함께 쓴다. 그림: VIRTUAL MACHINES는 App마다 guest OS + kernel과 Hypervisor, CONTAINERS는 App + its files와 Host OS kernel, shared by every container. VM의 격리가 더 강하다는 설명과 Docker Desktop이 작은 리눅스 VM 안에서 컨테이너를 실행한다는 설명',S_DL)
b+=TABLE(['','가상 머신','컨테이너'],[
['격리하는 방법','컴퓨터 한 대를 통째로 흉내 낸다','프로세스를 격리한다'],
['운영체제','저마다 자기 운영체제와 커널을 부팅한다','호스트의 커널을 함께 쓴다'],
['시작','운영체제를 부팅해야 한다','부팅할 운영체제가 없어 약 1초 만에 시작한다'],
['격리의 세기','더 강하다. 하이퍼바이저가 만든 경계로 나뉜다','커널을 함께 쓰고, 그 커널이 서로를 나눈다']])
b+=P('컨테이너는 "작은 가상 컴퓨터"가 아니라','**격리된 프로세스**입니다.','번호 1과 4758이 그것을 보여 줍니다.')
b+=BOX('**Windows에서는**','Docker 문서에 따르면 Windows와 macOS에서는 Docker Desktop이 작은 리눅스 가상 머신을 만들고 그 안에서 리눅스 컨테이너를 실행합니다. 리눅스 컨테이너에는 함께 쓸 리눅스 커널이 필요하기 때문입니다','이 글의 출력은 리눅스에서 Docker Engine을 직접 실행한 결과입니다. Docker Desktop에서는 확인하지 못했습니다')
b+=HR()
b+=H1('7. 묶음을 받아 띄우는 프로그램')
b+=P('두 번째 질문입니다.','포장한 것을 읽어서 띄워 주는 프로그램은','무엇이라고 부를까요.')
b+=IMG(12,'수_12_Docker문서_컨테이너_런타임.png','Docker 문서 "Alternative container runtimes": Docker Engine uses runc as the default container runtime. 본문 첫 문단: Docker Engine uses containerd for managing the container lifecycle, which includes creating, starting, and stopping containers. By default, containerd uses runc as its container runtime.',S_DR)
b+=P('Docker 문서에 답이 있습니다.')
b+=P('"**Docker Engine은 컨테이너의 생명주기 관리에','containerd를 사용한다.','기본적으로 containerd는','컨테이너 런타임으로 runc를 사용한다.**"')
b+=P('이름은 **컨테이너 런타임**입니다.')
b+=TABLE(['이름','Docker 문서의 설명'],[
['Docker Engine','앱을 이미지로 만들고 컨테이너로 실행하는 기술. `docker` 명령, API, `dockerd`로 이루어진다'],
['`dockerd`','오래 떠 있는 daemon 프로세스. 이미지와 컨테이너 같은 Docker 객체를 만들고 관리한다'],
['containerd','컨테이너를 만들고, 시작하고, 멈추는 생명주기를 관리한다'],
['runc','containerd가 기본으로 쓰는 컨테이너 런타임']])
b+=IMG(13,'수_13_도식_런타임이_지나가는_길.png','docker run 한 줄이 지나가는 길: docker(명령줄 도구) → dockerd(Docker Engine의 daemon) → containerd(컨테이너 생명주기 관리) → runc(기본 컨테이너 런타임) → /notes-server(컨테이너). 아래는 실제 프로세스 목록: dockerd 아래 containerd와 docker-proxy, containerd-shim-runc-v2 아래 /notes-server가 두 벌. docker info: Runtimes: io.containerd.runc.v2 runc, Default Runtime: runc',S_RT)
b+=P('실제 프로세스 목록에도 이 이름들이 보입니다.','`dockerd` 아래에 `containerd`가 떠 있습니다.')
b+=P('`/notes-server`의 부모는','`containerd-shim-runc-v2`라는 프로세스입니다.','컨테이너가 둘이니 두 벌입니다.')
b+=P('`docker info`에는','`Default Runtime: runc`라고 적혀 있습니다.')
b+=BOX('**확인된 것과 확인하지 못한 것**','확인: 프로세스 목록에 dockerd, containerd, containerd-shim-runc-v2가 있고 컨테이너의 프로그램이 그 아래에 달려 있다는 것','확인하지 못함: runc가 실행되는 순간. 목록을 볼 때 runc라는 이름의 프로세스는 남아 있지 않았습니다. shim과 runc가 일을 어떻게 나누는지는 이 글에서 다루지 않았습니다')
b+=HR()
b+=H1('8. 컨테이너 안의 서버는 어느 주소에서 기다려야 하나')
b+=P('서버 프로그램은 켤 때','어느 주소로 온 요청을 받을지 정합니다.')
b+=TABLE(['기다리는 주소','받는 요청'],[
['`127.0.0.1`','자기 자신에게서 온 요청만'],
['`0.0.0.0`','모든 주소로 온 요청']])
b+=P('컨테이너에서는 이 차이가 크게 드러납니다.','같은 이미지를 `127.0.0.1`에서만 기다리게 해서','실행했습니다.')
b+=CODE('docker run -d --name notes-local -e HOST=127.0.0.1 -p 8002:8000 reading-notes:1.0',[('-e HOST=127.0.0.1','#ffd43b')])
b+=BOX('**줄 단위로 보면**','`-e HOST=127.0.0.1`: 컨테이너 안에 환경 변수를 넣는다. 이 서버 프로그램은 `HOST` 값을 기다릴 주소로 쓴다','`-p 8002:8000`: 내 컴퓨터의 8002번을 컨테이너의 8000번에 잇는다','나머지는 앞의 명령과 같다')
b+=IMG(14,'수_14_터미널_컨테이너_안의_주소.png','docker run -d --name notes-local -e HOST=127.0.0.1 -p 8002:8000 reading-notes:1.0 실행, docker logs notes-local은 notes-server listening on 127.0.0.1:8000. docker ps에는 0.0.0.0:8002->8000/tcp로 포트가 이어져 있다. curl -i http://localhost:8002/notes는 curl: (56) Recv failure: Connection reset by peer. 0.0.0.0에서 기다리는 8000번 컨테이너는 200',S_RUN)
b+=P('`docker ps`에는 포트가 이어졌다고 나옵니다.','그런데 요청은','"연결이 끊겼다"는 오류로 끝납니다.')
b+=P('컨테이너는 자기만의 네트워크를 갖습니다.','컨테이너 안의 `127.0.0.1`은','**컨테이너 자신**을 가리킵니다.')
b+=P('7번의 프로세스 목록에 단서가 있습니다.','`docker-proxy`가 8000번으로 온 요청을','`172.17.0.2`로 넘기고 있습니다.')
b+=P('밖에서 들어온 요청은','컨테이너의 `127.0.0.1`이 아니라','다른 주소로 도착하는 것입니다.')
b+=P('그래서 `127.0.0.1`에서만 기다리는 서버는','이 요청을 받지 못했습니다.','(이 문단은 문서와 실행 결과를 이은 제 해석입니다.)')
b+=P('FastAPI 문서가 `fastapi run`을 두고','"0.0.0.0에서 연결을 대기하며,','예를 들어 컨테이너에서 이런 방식으로 실행한다"고','적어 둔 것과 맞닿습니다.')
b+=HR()
b+=H1('9. 컨테이너를 지워도 이미지는 남는다')
b+=IMG(15,'수_15_터미널_컨테이너_지우기.png','docker stop notes notes2 notes-local, docker rm notes notes2 notes-local 실행. docker ps -a는 비어 있고 curl -i http://localhost:8000/notes는 Couldn\'t connect to server. docker images에는 reading-notes:1.0이 그대로 남아 있다',S_RUN)
b+=P('컨테이너 셋을 멈추고 지웠습니다.','`docker ps -a`가 비었고','8000번 포트는 더 이상 응답하지 않습니다.')
b+=P('`docker images`에는','이미지가 그대로 남아 있습니다.')
b+=P('같은 이미지로 `docker run`을 다시 하니','새 컨테이너가 떠서 책 목록을 돌려줬습니다.')
b+=P('Docker 문서는 주의할 점을 하나 덧붙입니다.','"**컨테이너를 지우면','그 컨테이너가 쓴 것도 함께 사라진다.**"')
b+=P('남겨야 할 데이터는','컨테이너 밖에 두라는 뜻입니다.')
b+=HR()
b+=H1('10. 정리')
b+=IMG(16,'수_16_정리카드.png','정리 카드: Docker는 서버가 아니다(이미지와 컨테이너를 만들고 관리하는 도구), 이미지는 멈춰 있고 컨테이너는 돈다(docker ps에는 둘, docker images에는 하나), 컨테이너는 격리된 프로세스다(안에서는 1번, 밖에서는 4758번), 띄우는 쪽은 컨테이너 런타임이다(containerd와 runc). 컨테이너 안의 서버는 0.0.0.0에서 기다려야 한다')
b+=TABLE(['제 질문','확인한 것'],[
['도커는 무엇인가','이미지와 컨테이너를 만들고 관리하는 도구다. 서버 프로그램은 이미지 안에 따로 들어 있다'],
['포장한 것을 읽어 서버를 띄워 주는 프로그램은 무엇이라고 부르나','컨테이너 런타임이다. Docker에서는 Docker Engine이 containerd를 쓰고, containerd가 기본으로 runc를 쓴다']])
b+=BOX('**확인된 것과 확인되지 않은 것**','공식 문서로 확인: Dockerfile·이미지·컨테이너의 정의, 지시어 여섯 개의 뜻, 컨테이너와 가상 머신의 차이, Docker Engine·containerd·runc의 관계, FastAPI용 Dockerfile','직접 실행해 확인: 이미지 빌드와 history, 컨테이너 실행과 포트 연결, 이미지 하나로 컨테이너 둘, 컨테이너 안과 밖의 차이, 127.0.0.1과 0.0.0.0의 차이, 컨테이너를 지운 뒤에도 이미지가 남는 것','확인하지 못함: Python 기반 이미지의 빌드(기반 이미지를 내려받을 수 없었음), Windows의 Docker Desktop, 이미지를 저장소(registry)에 올리고 내려받는 과정, Docker Compose','제 해석: 8번에서 요청이 닿지 않은 이유의 설명')
b+=HR()
b+=H1('알게 된 것')
b+=P('**Docker는 서버가 아니라 포장하고 실행하는 도구였습니다.**','서버는 이미지 안에 들어 있는 프로그램입니다.')
b+=P('**이미지와 컨테이너는 파일과 프로세스의 관계였습니다.**','이미지 하나에서 컨테이너를 둘 띄웠고,','컨테이너를 지워도 이미지는 남았습니다.')
b+=P('**컨테이너는 작은 컴퓨터가 아니었습니다.**','밖에서 보면 4758번 프로세스,','안에서 보면 1번이었습니다.')
b+=HR()
b+=H1('참고자료')
b+=P('[[Docker 공식 문서 - What is a container? (Docker Learn)|https://docs.docker.com/learn/content/what-is-a-container/]]')
b+=P('[[Docker 공식 문서 - Write your first Dockerfile (Docker Learn)|https://docs.docker.com/learn/content/write-your-first-dockerfile/]]')
b+=P('[[Docker 공식 문서 - Docker Engine|https://docs.docker.com/engine/]]')
b+=P('[[Docker 공식 문서 - Alternative container runtimes|https://docs.docker.com/engine/daemon/alternative-runtimes/]]')
b+=P('[[Docker 공식 문서 - Base images (scratch)|https://docs.docker.com/build/building/base-images/]]')
b+=P('[[FastAPI 공식 문서 - 컨테이너의 FastAPI - 도커|https://fastapi.tiangolo.com/ko/deployment/docker/]]')
b+=P('[[FastAPI 공식 문서 - FastAPI CLI|https://fastapi.tiangolo.com/ko/fastapi-cli/]]')
b+=P('#Docker #도커 #Dockerfile #도커이미지 #컨테이너 #containerd #runc #백엔드입문 #AI활용 #개발입문')
import os
PAGE(T,b,os.environ.get('OUT','/home/claude/out/wed/2026-12-09_수_Docker란_이미지와_컨테이너.html'))
print('ok')
