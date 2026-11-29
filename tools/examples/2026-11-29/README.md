# 2026-11-29 실행분 (게시 예정 11-30 ~ 12-04)

| 요일 | 원고 스크립트 | 썸네일 | 도식·터미널 HTML |
|---|---|---|---|
| 월 | build_mon5.py | th_mon5.py | p_*.html |
| 화 | build_tue5.py | th_tue5.py | q_*.html |
| 수 | build_wed5.py | th_wed5.py | r_*.html |
| 목 | build_thu5.py | th_thu5.py | s_*.html |
| 금 | build_fri5.py | th_fri5.py | t_*.html |

- `run/` : 글에 실은 실제 실행 스크립트와 입력
  - `mon/` 저장 전후를 비교한 예제 페이지 (index_before.html, index_after.html, style.css)
  - `wed/` 설치 이름과 import 이름 확인 (find_names.py, normalize.py, 예제 패키지의 pyproject.toml)
  - `thu/` 529를 흉내 내는 로컬 테스트 서버(fake_api.py)와 재시도 예제(retry_demo.py)
  - `fri/reading-notes/` PreToolUse 훅 스크립트(.claude/hooks/guard.py), 설정(.claude/settings.json), 시험 입력(hook-tests/)
  - `fri/doctor-tests/` `claude doctor`로 검사해 본 설정 세 가지 (onFailure 오타, Write로 쓴 deny 규칙, 훅과 deny 규칙을 함께 둔 것)
- 공식 문서 캡처 원본은 저장소에 두지 않는다. 잘라 낸 결과만 `<게시일>_<요일>/` 폴더에 있다.
- 이번 주에 바뀐 것
  - `lib.py`: 글자 그대로의 `**`(예: `Edit(/src/**)`)를 원고에 `{**}`로 적으면 문자 참조로 바뀐다. 코드 상자 안의 `**`도 문자 참조로 바꾼다. 굵게 표시와 섞이지 않고, 점검 스크립트의 `**` 잔존 검사에 걸리지 않는다
  - `pushday.sh`: `git -c push.negotiate=true push`
  - 새 도우미: `stitch.py`(캡처 여러 조각을 위아래로 이어 붙이기), `longlines.py`(P 문단의 긴 줄 찾기), `pv.py`(원고 HTML 미리보기), `check.sh`(빌드 뒤 점검. 금지어 목록은 저장소에 올리지 않는다)
