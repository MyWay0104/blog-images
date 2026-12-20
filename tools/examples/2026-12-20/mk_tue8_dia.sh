#!/bin/bash
# 화요일(12/22) 글의 도식과 공식 문서 캡처를 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_tue8.py, 터미널 화면(11)은 mk_tue8_term.py
set -e
O=/home/claude/out/tue; C=/home/claude/work/cap8
python3 shot.py l_02.html "$O/화_02_도식_두_도구가_일하는_곳.png" 1080
python3 crop.py "$C/l_cc_overview.jpg" "$O/화_03_ClaudeCode문서_개요.png" 150 396
python3 crop.py "$C/l_pk_takeover.jpg" "$O/화_04_피클도움말_화면을_직접_조작하기.png" 8 466
python3 shot.py l_05.html "$O/화_05_도식_로그인을_푸는_두_방식.png" 1080
python3 crop.py "$C/l_cc_chrome.jpg" "$O/화_06_ClaudeCode문서_Chrome.png" 150 562
python3 crop.py "$C/l_cc_perm.jpg" "$O/화_07_ClaudeCode문서_권한_모드.png" 150 576
python3 crop.py "$C/l_cc_sched.jpg" "$O/화_08_ClaudeCode문서_일정에_따라_실행하기.png" 148 752
python3 stitch.py "$O/화_09_피클도움말_예약한_작업.png" "$C/l_pk_sched1.jpg:8:470" "$C/l_pk_sched2.jpg:30:250"
python3 shot.py l_10.html "$O/화_10_도식_반복되는_일을_맡기는_세_가지_길.png" 1080
python3 shot.py l_12.html "$O/화_12_도식_어디에_맡길까.png" 1080
python3 shot.py l_13.html "$O/화_13_정리카드.png" 1080
