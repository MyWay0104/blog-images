# 2026-12-20 실행분 (게시 예정 12-21 ~ 12-25)

| 요일 | 글 | 원고 스크립트 | 썸네일 | 터미널 화면 | 도식·터미널 HTML |
|---|---|---|---|---|---|
| 월 | 피클(Pickle) AI란? 전화·예약을 대신하는 AI 에이전트가 일하는 방식과 금고 | build_mon8.py | th_mon8.py | (없음) mk_mon8_dia.sh | k_*.html |
| 화 | 피클 vs Claude Code 차이: 반복 작업 자동화는 어디에 맡길까 | build_tue8.py | th_tue8.py | mk_tue8_term.py, mk_tue8_dia.sh | l_*.html |
| 수 | Qwen-SVG란? 그림·영상·글자·소리를 SVG 코드 한 파일로 만드는 방식 | build_wed8.py | th_wed8.py | mk_wed8_term.py, mk_wed8_dia.sh | m_*.html |
| 목 | Jev 성능 평가 정리: 독립 벤치마크 세 건으로 본 강점과 약점 | build_thu8.py | th_thu8.py | mk_thu8_term.py, mk_thu8_dia.sh | n_*.html |
| 금 | Next.js vs React vs Tailwind CSS vs shadcn/ui 차이: 네 도구가 맡는 층 | build_fri8.py | th_fri8.py | mk_fri8_term.py, mk_fri8_dia.sh | o_*.html |

- `run/` : 글에 실은 실제 실행 스크립트와 입력, 출력 기록
  - 월요일은 공식 페이지만 읽고 쓴 글이라 실행 폴더가 없다
  - `tue/` 독서 노트 CSV로 한 주 요약을 만드는 weekly_digest.py, 입력 notes.csv와 notes_plus.csv, 결과 digest.md
  - `wed/` 손으로 쓴 book.svg와 숫자 하나만 바꾼 book_to30.svg, Chromium으로 그려 좌표를 재는 render_svg.py와 check_edit.py, 보고서의 식을 numpy로 옮긴 mdct_toy.py, 숫자 검산 check_formulas.py, 그림을 그리는 plot_wave.py
  - `thu/` 공개 평가 자료의 숫자를 다시 계산하는 check_reports.py, 합성 데이터로 문턱값을 잡고 남겨 둔 글로 확인하는 gate_holdout.py, 결과를 그리는 plot_gate.py, 출력 기록(*.out)
  - `fri/` React 컴포넌트(components/), HTML과 CSS를 만드는 build.jsx, 브라우저에서 동작을 연결하는 client.jsx, React 없이 만든 vanilla.html, Chromium으로 버튼을 눌러 보는 check_page.py, 출력 기록(*.out)
- 스크립트 안의 경로(`/work/reading-notes-*`, `/home/claude/...`)는 실행한 환경의 것이다. 다른 곳에서 돌릴 때는 고쳐야 한다
- 공식 페이지 캡처 원본은 저장소에 두지 않는다. 잘라 낸 결과만 `<게시일>_<요일>/` 폴더에 있다. m_05.html은 같은 폴더의 m_book_0s.png, m_book_2s.png를, o_11.html은 o_shot_1.png ~ o_shot_3.png를 불러온다. 다섯 장 모두 직접 만든 파일을 Chromium으로 열어 찍은 화면이다
- 금요일 예제를 다시 돌리려면 react, react-dom, tailwindcss, esbuild, tsx가 필요하다. 실행한 환경에는 이미 설치되어 있어서 그 폴더를 `node_modules`로 연결해 썼다. 실행 순서는 `tsx build.jsx` → `esbuild client.jsx --bundle --jsx=automatic --minify --outfile=dist/client.js` → `python3 check_page.py`
- 금요일의 build.jsx는 Tailwind CSS 패키지의 `compile` 함수를 직접 부른다. 문서에 사용법이 안내된 함수가 아니다. 평소에는 Tailwind의 CLI나 빌드 도구용 플러그인을 쓴다
- 이번 주에 바뀐 것
  - 공용 도구(lib.py, term6.py 등)는 바뀌지 않았다. `tools/`의 파일과 같다
  - 여러 조각을 이어 붙인 캡처가 늘었다(stitch.py). 저자 사진이나 로고가 있는 줄을 빼고 필요한 문단만 남기려는 것이다. 이어 붙였다는 사실은 원고의 출처 줄에 적는다
- 실행 환경 메모 (2026-12-20, 리눅스 샌드박스)
  - Python 3.13.18, pydantic 2.13.5, numpy 2.5.3, matplotlib 3.11.2
  - Node.js 22.23.5, react 19.2.8, react-dom 19.2.8, tailwindcss 4.3.3, esbuild 0.28.2, tsx 4.23.12
  - Playwright로 띄운 Chromium 158.0.8127.36
  - 패키지 설치는 할 수 없어서, 이미 설치되어 있던 것만 썼다
