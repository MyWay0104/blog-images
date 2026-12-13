#!/bin/bash
# 수요일(12/16) 글의 도식과 공식 문서·실제 화면 캡처를 원고 순서의 파일 이름으로 만든다. 터미널 화면(06, 08, 12, 14, 15)은 mk_wed7_term.py, 썸네일(01)은 th_wed7.py
set -e
O=/home/claude/out/wed; C=/home/claude/work/cap7
python3 shot.py h_02.html "$O/수_02_도식_빈_줄_하나의_차이.png" 1080
python3 crop.py "$C/wed_dingus_stuck.jpg" "$O/수_03_dingus_붙여_쓴_경우.png" 6 400
python3 crop.py "$C/wed_cm_thematic.jpg" "$O/수_04_CommonMark명세_구분선과_제목이_겹칠_때.png" 6 440
python3 stitch.py "$O/수_05_CommonMark명세_Setext_제목.png" "$C/wed_cm_setext_def.jpg:6:440" "$C/wed_cm_ex95.jpg:6:210"
python3 stitch.py "$O/수_07_CommonMark명세_네_가지_해석.png" "$C/wed_cm_compat.jpg:6:424" "$C/wed_cm_compat.jpg:622:862"
python3 crop.py "$C/wed_notion_v1_divider.jpg" "$O/수_09_Notion문서_v1의_구분선과_빈_줄.png" 6 316
python3 crop.py "$C/wed_notion_migrate_structure.jpg" "$O/수_10_Notion문서_v1과_v2의_블록_사이.png" 6 640
python3 shot.py h_11.html "$O/수_11_도식_두_규칙이_만나는_자리.png" 1080
python3 crop.py "$C/wed_dingus_blank.jpg" "$O/수_13_dingus_빈_줄을_넣은_경우.png" 6 410
python3 shot.py h_16.html "$O/수_16_정리카드.png" 1080
