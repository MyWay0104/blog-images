#!/bin/bash
# 화요일(12/15) 글의 도식과 공식 문서 캡처를 원고 순서의 파일 이름으로 만든다. 터미널 화면(05, 07, 09, 10, 13)은 mk_tue7_term.py, 썸네일(01)은 th_tue7.py
set -e
O=/home/claude/out/tue; C=/home/claude/work/cap7
python3 shot.py g_02.html "$O/화_02_도식_아래에서부터_두_줄.png" 1080
python3 crop.py "$C/tue_py_ki.jpg" "$O/화_03_Python문서_KeyboardInterrupt.png" 6 232
python3 crop.py "$C/tue_py_signal.jpg" "$O/화_04_Python문서_SIGINT와_KeyboardInterrupt.png" 6 300
python3 shot.py g_06.html "$O/화_06_도식_호출이_내려간_길.png" 1080
python3 crop.py "$C/tue_py_hier.jpg" "$O/화_08_Python문서_예외_계층.png" 8 272
python3 shot.py g_11.html "$O/화_11_도식_누가_먼저_끝냈는가.png" 1080
python3 crop.py "$C/tue_requests_timeouts.jpg" "$O/화_12_Requests문서_Timeouts.png" 8 700
python3 stitch.py "$O/화_14_Ollama문서_모델이_메모리에_머무는_시간.png" "$C/tue_ollama_preload.jpg:8:182" "$C/tue_ollama_preload.jpg:598:886"
python3 crop.py "$C/tue_ollama_ps.jpg" "$O/화_15_Ollama문서_ollama_ps.png" 8 652
python3 shot.py g_16.html "$O/화_16_정리카드.png" 1080
