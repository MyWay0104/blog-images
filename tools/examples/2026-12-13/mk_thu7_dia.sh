#!/bin/bash
# 목요일(12/17) 글의 도식과 공식 문서 캡처를 원고 순서의 파일 이름으로 만든다. 터미널 화면(07, 08, 11)은 mk_thu7_term.py, 썸네일(01)은 th_thu7.py
# 04번은 run/thu 의 measure.py 가 찍은 Chromium 실제 화면 두 장(i_shot_case0.png, i_shot_case1.png)을 나란히 놓은 것
set -e
O=/home/claude/out/thu; C=/home/claude/work/cap7
python3 shot.py i_02.html "$O/목_02_도식_굴리는_스크롤과_보내는_스크롤.png" 1080
python3 stitch.py "$O/목_03_MDN_scroll-behavior.png" "$C/thu_mdn_scroll_behavior_top.jpg:6:225" "$C/thu_mdn_scroll_behavior_values.jpg:0:142" "$C/thu_mdn_scroll_behavior_values.jpg:592:862"
python3 shot.py i_04.html "$O/목_04_Chromium화면_제목이_멈춘_자리.png" 1080
python3 stitch.py "$O/목_05_W3C명세_scroll-margin.png" "$C/thu_w3c_scroll_margin_head.jpg:6:50" "$C/thu_w3c_scroll_margin_body.jpg:6:316"
python3 shot.py i_06.html "$O/목_06_도식_scroll-margin-top이_하는_일.png" 1080
python3 stitch.py "$O/목_09_MDN_prefers-reduced-motion.png" "$C/thu_mdn_prm_top.jpg:6:205" "$C/thu_mdn_prm_top.jpg:345:460" "$C/thu_mdn_prm_syntax.jpg:0:300"
python3 crop.py "$C/thu_mdn_where.jpg" "$O/목_10_MDN_where.png" 6 305
python3 shot.py i_12.html "$O/목_12_정리카드.png" 1080
