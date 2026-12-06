# 2026-12-06 실행분 (게시 예정 12-07 ~ 12-11)

| 요일 | 글 | 원고 스크립트 | 썸네일 | 터미널 화면 | 도식·터미널 HTML |
|---|---|---|---|---|---|
| 월 | Nginx란? 웹서버와 localhost | build_mon6.py | th_mon6.py | mk_mon6_term.py | a_*.html |
| 화 | FastAPI와 uvicorn 차이 | build_tue6.py | th_tue6.py | mk_tue6_term.py | b_*.html |
| 수 | Docker란? 이미지와 컨테이너 | build_wed6.py | th_wed6.py | mk_wed6_term.py | c_*.html |
| 목 | Kubernetes Pod와 컨테이너 차이 | build_thu6.py | th_thu6.py | mk_thu6_term.py | d_*.html |
| 금 | SDK란? API·라이브러리·프레임워크 차이 | build_fri6.py | th_fri6.py | mk_fri6_term.py, mk_fri6_dia.sh | e_*.html |

- `run/` : 글에 실은 실제 실행 스크립트와 입력
  - `mon/` 같은 폴더를 `file://`과 `http://localhost`로 열어 본 기록 (reading-notes/, open_two_ways.py, run_all.sh, run_all.out)
  - `tue/` ASGI 앱 세 가지 (main.py는 uvicorn 문서의 빠른 시작 예제, mirror.py는 받은 scope를 돌려주는 앱, notes_app.py는 Starlette 앱)
  - `wed/` 표준 라이브러리만 쓴 작은 HTTP 서버(main.go)와 네 줄짜리 `FROM scratch` Dockerfile
  - `thu/` 복제본 서버(main.go), 요청을 번갈아 넘겨주는 프록시(lb/main.go), 사용자 5명 흉내(users.py), 동시 요청 5개(slow5.py)
  - `fri/` 호출 방향과 층 확인 (lib_call.py, fw_call.py, fake_server.py, layers.py, who_raised.py, 출력 기록 layers.out·who_raised.out)
- 빌드한 바이너리(notes-server, replica, lb-bin)와 서버 로그는 올리지 않았다. `CGO_ENABLED=0 go build`로 다시 만들 수 있다.
- 공식 문서 캡처 원본은 저장소에 두지 않는다. 잘라 낸 결과만 `<게시일>_<요일>/` 폴더에 있다. a_06.html과 e_10.html은 같은 폴더의 그림(a_render_*.png, e_gh_*.png)을 불러온다.
- 이번 주에 바뀐 것
  - `term6.py`(새로 만듦): 터미널 화면 재구성 도우미. 창 여러 개, 창마다 글자 크기, 줄 강조 네 가지(노랑·초록·빨강·파랑). `tools/term6.py`에도 같은 파일이 있다
  - 금요일 이미지는 원고를 쓰면서 번호를 다시 매겼다. e_NN.html의 NN은 최종 이미지 번호와 같다
- 실행 환경 메모 (2026-12-06, 리눅스 샌드박스)
  - Python 3.13.18, pip 26.2.1, Go 1.24.7, Docker Engine 29.9.3
  - Docker Hub에서 이미지를 받을 수 없어 `FROM scratch` 이미지만 만들었다. Kubernetes는 실행하지 않았다
  - fastapi, openai, langchain은 설치되어 있지 않았다. uvicorn 0.54.0, starlette 1.7.0, httpx2 2.13.1, httpcore2 2.13.1, h11 0.16.0은 설치되어 있었다
