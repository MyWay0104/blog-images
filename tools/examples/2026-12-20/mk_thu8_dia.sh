#!/bin/bash
# 목요일(12/24) 글의 도식, 공식 페이지 캡처, 실행 결과 그림을 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_thu8.py, 터미널 화면(12, 15)은 mk_thu8_term.py
set -e
O=/home/claude/out/thu; C=/home/claude/work/cap8; R=/work/reading-notes-gate
python3 crop.py "$C/n_ts_nuance.jpg" "$O/목_02_TypeSafe발표문_Nuance.png" 35 312
python3 shot.py n_03.html "$O/목_03_도식_무엇과_견줘서_맞았다고_하나.png" 1080
python3 shot.py n_04.html "$O/목_04_도식_누가_무엇으로_재_봤나.png" 1080
python3 crop.py "$C/n_vals_kt.jpg" "$O/목_05_ValsAI보고서_Key_Takeaways.png" 100 490
python3 shot.py n_06.html "$O/목_06_도식_같은_모델인데_성적이_갈렸다.png" 1080
python3 crop.py "$C/n_vals_legal.jpg" "$O/목_07_ValsAI보고서_법률_과제_결과.png" 90 520
python3 crop.py "$C/n_arxiv_abs.jpg" "$O/목_08_arXiv_논문_초록.png" 36 578
python3 shot.py n_09.html "$O/목_09_도식_점수가_높은_곳과_낮은_곳.png" 1080
python3 shot.py n_10.html "$O/목_10_도식_읽어_내는_판정과_끌어내는_판정.png" 1080
python3 shot.py n_11.html "$O/목_11_도식_퍼진_숫자와_다시_잰_숫자.png" 1080
python3 crop.py "$C/n_vals_test.jpg" "$O/목_13_ValsAI보고서_내_일감으로_시험하는_네_단계.png" 95 430
python3 shot.py n_14.html "$O/목_14_도식_30으로_잡고_70으로_확인한다.png" 1080
cp "$R/gate.png" "$O/목_16_그림_남겨_둔_글에서_잰_오류율.png"
python3 stitch.py "$O/목_17_Vercel공식글_첫_24시간_도입.png" "$C/n_vercel1.jpg:85:236" "$C/n_vercel1.jpg:312:536" "$C/n_vercel2.jpg:105:330"
python3 crop.py "$C/n_lf_good.jpg" "$O/목_18_Langfuse공식글_Jev가_맞는_곳.png" 98 378
python3 crop.py "$C/n_ts_models.jpg" "$O/목_19_TypeSafe문서_현재_모델.png" 150 700
python3 shot.py n_20.html "$O/목_20_정리카드.png" 1080
