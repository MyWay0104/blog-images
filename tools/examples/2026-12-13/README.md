# 2026-12-13 실행분 (게시 예정 12-14 ~ 12-18)

| 요일 | 글 | 원고 스크립트 | 썸네일 | 터미널 화면 | 도식·터미널 HTML |
|---|---|---|---|---|---|
| 월 | Python `if __name__ == "__main__"` 뜻: `__init__.py`·`__main__.py`와의 차이 | build_mon7.py | th_mon7.py | mk_mon7_term.py, mk_mon7_dia.sh | f_*.html |
| 화 | Python KeyboardInterrupt 오류 해결: recv_into에서 멈춘 traceback 읽는 법 | build_tue7.py | th_tue7.py | mk_tue7_term.py, mk_tue7_dia.sh | g_*.html |
| 수 | Markdown 구분선 `---` 오류 해결: 문단이 제목으로 바뀌는 이유 (Setext 제목) | build_wed7.py | th_wed7.py | mk_wed7_term.py, mk_wed7_dia.sh | h_*.html |
| 목 | CSS scroll-margin-top 설정법: 목차 이동 때 제목이 고정 헤더에 가려질 때 | build_thu7.py | th_thu7.py | mk_thu7_term.py, mk_thu7_dia.sh | i_*.html |
| 금 | Claude Code MCP Tool Search란? 도구 정의를 미뤄 두는 방식과 ENABLE_TOOL_SEARCH 설정 | build_fri7.py | th_fri7.py | (없음) mk_fri7_dia.sh | j_*.html |

- `run/` : 글에 실은 실제 실행 스크립트와 입력, 출력 기록
  - `mon/reading-notes-py/` 직접 실행과 import에서 `__name__`이 달라지는 것을 보는 파일들 (notes.py, report.py, 한 줄을 넣기 전의 notes_step1.py.txt, 패키지 notes_tool). `mon/uv-init-reading-notes/`는 `uv init reading-notes`가 만든 파일과 이름만 바꾼 hello.py. 이 요일은 출력 기록 파일을 따로 남기지 않았다
  - `tue/` 30초 뒤에 답하는 연습용 서버(slow_server.py), 3초마다 한 줄씩 보내는 서버(drip_server.py), 요청 파일 다섯 개(ask*.py), 출력 기록(*.out). Ctrl+C 대신 `kill -INT`로 SIGINT를 보냈다
  - `wed/` 구분선 줄만 바꾼 Markdown 파일들(note_*.md), 변환기 여덟 가지로 돌리는 render_all.py, 결과 태그만 표로 뽑는 summary.py, 구분선 앞에 빈 줄을 넣는 fix_rules.py, Chromium 375px 측정 render_mobile.py, markdownlint 설정 lint_atx.json, 출력 기록(*.out)
  - `thu/` 고정 헤더와 목차가 있는 시험용 페이지를 만드는 make_page.py와 결과 index.html, base.css, 경우별 CSS(css/), Chromium으로 재는 measure.py, 출력 기록 measure.out
  - 금요일은 공식 문서만 읽고 쓴 글이라 실행 폴더가 없다
- 스크립트 안의 경로(`/work/reading-notes-*`, `file:///work/...`)는 실행한 환경의 것이다. 다른 곳에서 돌릴 때는 고쳐야 한다
- 서버 로그와 pid 파일, `__pycache__`, 변환해서 생긴 HTML은 올리지 않았다
- 공식 문서 캡처 원본은 저장소에 두지 않는다. 잘라 낸 결과만 `<게시일>_<요일>/` 폴더에 있다. i_04.html은 같은 폴더의 그림(i_shot_case0.png, i_shot_case1.png)을 불러온다. 이 두 장은 measure.py가 찍은 Chromium 화면이다
- 이번 주에 바뀐 것
  - `lib.py`: 글자 그대로의 등호 두 개(예: `if __name__ == "__main__":`)는 문단·표·상자에 `{==}`로 적는다. 형광펜 표시(`==형광펜==`)와 섞이지 않게 숫자 문자 참조(`&#61;&#61;`)로 바뀐다. `tools/lib.py`에도 같은 파일이 있다
  - 요일마다 도식과 캡처를 만드는 `mk_<요일>7_dia.sh`를 따로 두었다. 번호를 다시 매길 때 이 파일의 출력 이름만 고치면 된다
- 실행 환경 메모 (2026-12-13, 리눅스 샌드박스)
  - Python 3.13.18, uv 0.11.32, requests 2.34.2, urllib3 2.8.0
  - markdown-it-py 4.2.0, marko 2.1.2, mistune 3.4.0, Markdown 3.11, marked 18.0.10, pandoc 3.1.3, markdownlint-cli 0.49.0
  - Playwright로 띄운 Chromium 158.0.8127.36
  - 패키지 설치는 할 수 없어서, 이미 설치되어 있던 것만 썼다
