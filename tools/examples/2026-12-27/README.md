# 2026-12-27 실행분 (게시 예정 12-28 ~ 2027-01-01)

| 요일 | 글 | 원고 스크립트 | 썸네일 | 도식·터미널 스크립트 | 도식·터미널 HTML |
|---|---|---|---|---|---|
| 월 | GPT 뜻: Generative Pre-trained Transformer와 ChatGPT의 차이 | build_mon9.py | th_mon9.py | dia_mon9.py, mk_mon9_dia.sh, mk_mon9_term.py | p_*.html |
| 화 | GPT decoder-only 구조란? 인코더를 뺀 이유와 causal mask | build_tue9.py | th_tue9.py | dia_tue9.py, mk_tue9_dia.sh, mk_tue9_term.py | q_*.html |
| 수 | tweakcn 사용법: Tailwind CSS·shadcn/ui 테마를 코드로 가져와 적용하기 | build_wed9.py | th_wed9.py | dia_wed9.py, mk_wed9_dia.sh, mk_wed9_term.py | r_*.html |
| 목 | Tailwind CSS v4 @theme inline이란? --primary가 bg-primary가 되는 과정 | build_thu9.py | th_thu9.py | dia_thu9.py, mk_thu9_dia.sh, mk_thu9_term.py | s_*.html |
| 금 | WCAG 명암비 4.5:1 계산 방법: 테마 색 대비를 숫자로 확인하기 | build_fri9.py | th_fri9.py | dia_fri9.py, mk_fri9_dia.sh, mk_fri9_term.py | t_*.html |

- 금요일 글은 게시일이 2027-01-01이다. 2027년 게시분의 이미지는 연도별 새 저장소에 올리기로 했고, 이 문서를 쓰는 시점에는 그 저장소가 아직 없다. 그래서 이 저장소에는 금요일 글의 이미지 폴더가 없고 스크립트만 있다
- `run/` : 글에 실은 실제 실행 스크립트와 입력, 출력 기록(*.out)
  - `mon/` 문장 몇 개로 "다음 단어 표"를 만들어 한 단어씩 이어 쓰는 next_word.py
  - `tue/` numpy로 만든 작은 self-attention에 causal mask를 씌웠다 벗겼다 하며 비교하는 mask_demo.py, 그림에 쓴 가중치 mask.json
  - `wed/` tweakcn에서 내보낸 테마 tweakcn-export.css, 기존 CSS globals.css, 색 토큰만 옮기는 merge_tokens.py와 그 결과 globals.merged.css, Tailwind로 컴파일하는 build.mjs, Chromium으로 계산된 값을 읽는 check_theme.py
  - `thu/` `@theme` 연결을 세 가지로 바꿔 컴파일하는 lab.mjs와 font_lab.mjs, `.dark` 안의 버튼 색을 읽는 check_dark.py, 제목에 실제로 쓰인 글꼴을 읽는 check_font.py
  - `fri/` WCAG 2.2의 정의대로 명암비를 계산하는 contrast.py, 계산 과정을 출력하는 steps.py, 답을 아는 값으로 확인하는 check_basic.py, oklch 색을 Chromium으로 칠해 hex와 견주는 check_oklch.py, 테마의 색 쌍을 계산하는 check_theme.py, 화면 조각을 그리고 브라우저의 계산값으로 다시 계산하는 preview.py, 기준을 넘는 후보를 찾는 suggest.py, 테마 값 vintage-paper.json과 theme-oklch.css
- 스크립트 안의 경로(`/work/reading-notes-*`, `/home/claude/...`)는 실행한 환경의 것이다. 다른 곳에서 돌릴 때는 고쳐야 한다
- 공식 페이지 캡처 원본은 저장소에 두지 않는다. 잘라 낸 결과만 `<게시일>_<요일>/` 폴더에 있다
- r_shot_*.png, s_shot_*.png, t_shot_*.png는 직접 만든 파일을 Chromium으로 열어 찍은 화면이다. r_13.html, s_11.html, s_15.html, t_10.html, t_17.html, t_19.html이 불러온다. t_shot_*.png는 글자가 작아 배율을 높여 찍었다(회색 글자 2배, 나머지 1.5배)
- 수요일과 목요일 예제를 다시 돌리려면 tailwindcss 패키지가 필요하다. 실행한 환경에는 이미 설치되어 있어서 그 폴더를 `node_modules`로 연결해 썼다. build.mjs, lab.mjs, font_lab.mjs는 Tailwind CSS 패키지의 `compile` 함수를 직접 부른다. 문서에 사용법이 안내된 함수가 아니다. 평소에는 Tailwind의 CLI나 빌드 도구용 플러그인을 쓴다
- 금요일의 `tweakcn_shown` 값(vintage-paper.json)은 tweakcn 편집기의 Contrast Checker 화면에 표시된 숫자를 옮겨 적은 것이다. 다크 모드 숫자는 화면 캡처 없이 페이지에 표시된 글자를 읽어 옮겼다
- 이번 주에 바뀐 것
  - 공용 도구에 sheet.py가 생겼다(만든 그림을 한 장에 모아 훑어보는 용도). 나머지 공용 도구는 `tools/`의 파일과 같다
  - 도식 HTML을 `dia_<요일>9.py`가 만든다. 이전에는 HTML을 하나씩 직접 썼다
  - 금요일의 09번 그림은 이어지는 두 화면을 틈 없이 이었다. stitch.py는 조각 사이에 생략 표시를 넣기 때문에 쓰지 않았고, mk_fri9_dia.sh 안에서 직접 붙였다
- 실행 환경 메모 (2026-12-27, 리눅스 샌드박스)
  - Python 3.13.18, pydantic 2.13.5, numpy 2.5.3
  - Node.js 22.23.5, tailwindcss 4.3.3
  - Playwright로 띄운 Chromium 158.0.8127.36
  - 패키지 설치는 할 수 없어서, 이미 설치되어 있던 것만 썼다
