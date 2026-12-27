#!/bin/bash
# 수요일(12/30) 글의 도식과 공식 화면 캡처를 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_wed9.py, 터미널 화면(12, 14)은 mk_wed9_term.py
set -e
O=/home/claude/out/wed; C=/home/claude/work/cap9
python3 dia_wed9.py
python3 shot.py r_02.html "$O/수_02_도식_고르고_내보내고_넣는다.png" 1080
python3 crop.py "$C/r_home.jpg" "$O/수_03_tweakcn_첫_화면.png" 150 745 150 1020
python3 crop.py "$C/r_list.jpg" "$O/수_04_tweakcn_편집기와_테마_목록.png" 66 720 0 770
python3 crop.py "$C/r_vintage.jpg" "$O/수_05_tweakcn_Vintage_Paper_적용.png" 66 450 0 1180
python3 crop.py "$C/r_code_npm.jpg" "$O/수_06_tweakcn_Code_창.png" 82 738 142 1038
python3 shot.py r_07.html "$O/수_07_도식_내보낸_코드의_덩어리.png" 1080
python3 stitch.py "$O/수_08_shadcn문서_CSS_변수로_테마.png" "$C/r_shadcn1.jpg:256:386" "$C/r_shadcn2.jpg:584:668"
python3 crop.py "$C/r_shadcn2.jpg" "$O/수_09_shadcn문서_Token_Convention.png" 84 566
python3 crop.py "$C/r_cli.jpg" "$O/수_10_shadcn문서_CLI_add.png" 70 840
python3 shot.py r_11.html "$O/수_11_도식_가져오는_두_가지_방법.png" 1080
python3 shot.py r_13.html "$O/수_13_실제_화면_덮어쓰기와_병합.png" 1080
python3 shot.py r_15.html "$O/수_15_도식_덮어쓰면_색_말고도_바뀐다.png" 1080
python3 shot.py r_16.html "$O/수_16_도식_정리.png" 1080
