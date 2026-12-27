#!/bin/bash
# 목요일(12/31) 글의 도식과 공식 문서 캡처를 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_thu9.py, 터미널 화면(05, 10, 14)은 mk_thu9_term.py
set -e
O=/home/claude/out/thu; C=/home/claude/work/cap9
python3 dia_thu9.py
python3 shot.py s_02.html "$O/목_02_도식_primary가_bg-primary가_되는_길.png" 1080
python3 crop.py "$C/s_tw_what.jpg" "$O/목_03_Tailwind문서_theme_variables란.png" 125 720
python3 crop.py "$C/s_tw_ns.jpg" "$O/목_04_Tailwind문서_namespaces.png" 125 880
python3 shot.py s_06.html "$O/목_06_도식_연결이_있어야_클래스가_생긴다.png" 1080
python3 crop.py "$C/s_tw_inline.jpg" "$O/목_07_Tailwind문서_inline_옵션.png" 125 690
python3 crop.py "$C/s_tw_why.jpg" "$O/목_08_Tailwind문서_변수가_풀리는_곳.png" 150 530
python3 shot.py s_09.html "$O/목_09_도식_변수는_정의된_곳에서_정해진다.png" 1080
python3 shot.py s_11.html "$O/목_11_실제_화면_dark_안의_버튼.png" 1080
python3 crop.py "$C/s_shadcn_add.jpg" "$O/목_12_shadcn문서_Adding_New_Tokens.png" 70 755
python3 crop.py "$C/s_tw_code_theme.jpg" "$O/목_13_tweakcn_Code_창의_글꼴_줄.png" 302 697 167 1028
python3 shot.py s_15.html "$O/목_15_실제_화면_글꼴_세_경우.png" 1080
python3 shot.py s_16.html "$O/목_16_도식_왼쪽_이름과_오른쪽_이름.png" 1080
python3 shot.py s_17.html "$O/목_17_도식_정리.png" 1080
