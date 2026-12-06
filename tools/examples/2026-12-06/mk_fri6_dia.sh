#!/bin/bash
# 금요일(12/11) 글의 도식과 공식 페이지 캡처를 원고 순서의 파일 이름으로 만든다. 터미널 화면(06, 11, 12)은 mk_fri6_term.py, 썸네일(01)은 th_fri6.py 가 만든다
# 02, 04, 05, 08 은 2026-12-06 에 PC 앱 브라우저로 캡처한 화면을 잘라 만든 것이라 여기서 다시 만들지 않는다 (원본 캡처는 공개 저장소에 올리지 않는다)
set -e
O=/home/claude/out/fri; C=/home/claude/work/cap6
python3 shot.py e_03.html "$O/금_03_도식_네_단어.png" 1080
python3 shot.py e_07.html "$O/금_07_도식_누가_누구를_부르나.png" 1080
python3 crop.py "$C/fri_fastapi_pathfunc.jpg" "$O/금_09_FastAPI문서_경로_처리_함수.png" 8 545
python3 shot.py e_10.html "$O/금_10_OpenAI_저장소의_두_이름.png" 1080
python3 shot.py e_13.html "$O/금_13_도식_층과_의존성.png" 1080
python3 shot.py e_14.html "$O/금_14_정리카드.png" 1080
