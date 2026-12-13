#!/bin/bash
# 월요일(12/14) 글의 도식과 공식 문서 캡처를 원고 순서의 파일 이름으로 만든다. 터미널 화면(04, 06, 07, 09, 11, 12)은 mk_mon7_term.py, 썸네일(01)은 th_mon7.py
set -e
O=/home/claude/out/mon; C=/home/claude/work/cap7
python3 shot.py f_02.html "$O/월_02_도식_이름이_닮은_다섯_가지.png" 1080
python3 crop.py "$C/mon_main_name.jpg" "$O/월_03_Python문서_name이_main이_될_때.png" 8 338
python3 crop.py "$C/mon_tut_script.jpg" "$O/월_05_Python문서_모듈을_스크립트로_실행하기.png" 8 478
python3 crop.py "$C/mon_tut_packages.jpg" "$O/월_08_Python문서_패키지와_init_py.png" 192 735
python3 crop.py "$C/mon_main_py.jpg" "$O/월_10_Python문서_패키지의_main_py.png" 8 492
python3 shot.py f_13.html "$O/월_13_도식_명령마다_실행되는_것.png" 1080
python3 shot.py f_14.html "$O/월_14_정리카드.png" 1080
