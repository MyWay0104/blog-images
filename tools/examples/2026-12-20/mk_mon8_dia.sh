#!/bin/bash
# 월요일(12/21) 글의 도식과 공식 페이지 캡처를 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_mon8.py. 이 글에는 터미널 화면이 없다(써 보지 않은 제품의 공식 자료 정리)
set -e
O=/home/claude/out/mon; C=/home/claude/work/cap8
python3 shot.py k_02.html "$O/월_02_도식_답하는_AI와_대신_하는_AI.png" 1080
python3 crop.py "$C/k_what.jpg" "$O/월_03_피클도움말_피클은_어떤_앱인가요.png" 8 522
python3 shot.py k_04.html "$O/월_04_도식_피클이_일하는_곳.png" 1080
python3 crop.py "$C/k_savelogin.jpg" "$O/월_05_피클도움말_사이트_로그인_저장하기.png" 8 626
python3 shot.py k_06.html "$O/월_06_도식_부탁_한_건의_순서.png" 1080
python3 crop.py "$C/k_delegate.jpg" "$O/월_07_피클도움말_피클에게_일_맡기기.png" 10 746
python3 crop.py "$C/k_confirm.jpg" "$O/월_08_피클도움말_결제_전_확인.png" 10 602
python3 shot.py k_09.html "$O/월_09_도식_금고가_지키는_것.png" 1080
python3 stitch.py "$O/월_10_피클보안페이지_봉인된_금고와_지키는_범위.png" "$C/k_iso1.jpg:10:646" "$C/k_iso3.jpg:10:216"
python3 crop.py "$C/k_who.jpg" "$O/월_11_피클보안페이지_누가_무엇을_볼_수_있나요.png" 8 582
python3 crop.py "$C/k_disconnect.jpg" "$O/월_12_피클도움말_연결을_끊으면.png" 10 602
python3 crop.py "$C/k_usage.jpg" "$O/월_13_피클도움말_사용량_한도.png" 10 586
python3 crop.py "$C/k_terms.jpg" "$O/월_14_피클이용약관_제4조.png" 18 516
python3 shot.py k_15.html "$O/월_15_정리카드.png" 1080
