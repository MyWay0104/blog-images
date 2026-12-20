#!/bin/bash
# 금요일(12/25) 글의 도식, 공식 문서 캡처, 실제 화면 그림을 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_fri8.py, 터미널 화면(10, 12)은 mk_fri8_term.py
set -e
O=/home/claude/out/fri; C=/home/claude/work/cap8
python3 shot.py o_02.html "$O/금_02_도식_네_도구는_맡는_층이_다르다.png" 1080
python3 stitch.py "$O/금_03_React문서_React의_정의.png" "$C/o_react_home.jpg:232:338" "$C/o_react_home.jpg:540:745"
python3 crop.py "$C/o_next_what.jpg" "$O/금_04_Nextjs문서_What_is_Nextjs.png" 130 425
python3 crop.py "$C/o_next_pre.jpg" "$O/금_05_Nextjs문서_먼저_알아야_할_것.png" 130 500
python3 crop.py "$C/o_tw_install.jpg" "$O/금_06_Tailwind문서_동작_방식.png" 140 370
python3 crop.py "$C/o_sh_intro.jpg" "$O/금_07_shadcn문서_Introduction.png" 75 440
python3 crop.py "$C/o_sh_add.jpg" "$O/금_08_shadcn문서_CLI_add.png" 65 420
python3 shot.py o_09.html "$O/금_09_도식_처음_생각에서_고친_다섯_가지.png" 1080
python3 shot.py o_11.html "$O/금_11_실제화면_카드_한_장의_세_단계.png" 1080
python3 shot.py o_13.html "$O/금_13_도식_직접_한_일과_Nextjs가_맡는_일.png" 1080
python3 shot.py o_14.html "$O/금_14_도식_무엇을_빼거나_바꿀_수_있나.png" 1080
python3 shot.py o_15.html "$O/금_15_정리카드.png" 1080
