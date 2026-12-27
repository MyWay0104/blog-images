#!/bin/bash
# 월요일(12/28) 글의 도식과 공식 자료 캡처를 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_mon9.py, 터미널 화면(12, 14)은 mk_mon9_term.py
set -e
O=/home/claude/out/mon; C=/home/claude/work/cap9
python3 dia_mon9.py
python3 shot.py p_02.html "$O/월_02_도식_GPT_세_글자의_뜻.png" 1080
python3 crop.py "$C/p_attn.jpg" "$O/월_03_arXiv_Attention_Is_All_You_Need.png" 36 340 0 507
python3 stitch.py "$O/월_04_OpenAI논문_제목과_초록.png" "$C/p_paper1b.jpg:26:170" "$C/p_paper1b.jpg:300:497"
python3 stitch.py "$O/월_05_OpenAI글_2018_두_아이디어의_결합.png" "$C/p_gpt1top.jpg:138:366" "$C/p_gpt1.jpg:168:334" "$C/p_gpt1b.jpg:146:222"
python3 shot.py p_06.html "$O/월_06_도식_먼저_배우고_나중에_맞춘다.png" 1080
python3 crop.py "$C/p_paper6.png" "$O/월_07_OpenAI논문_표2_모델_이름.png" 34 286
python3 crop.py "$C/p_repo.jpg" "$O/월_08_OpenAI저장소_README.png" 292 700
python3 crop.py "$C/p_bert.jpg" "$O/월_09_BERT논문_OpenAI_GPT_표기.png" 118 292
python3 crop.py "$C/p_gpt2.jpg" "$O/월_10_OpenAI글_2019_GPT-2.png" 194 470
python3 shot.py p_11.html "$O/월_11_도식_GPT라는_이름이_붙기까지.png" 1080
python3 shot.py p_13.html "$O/월_13_도식_표_자리에_Transformer.png" 1080
python3 crop.py "$C/p_help.jpg" "$O/월_15_OpenAI도움말_ChatGPT란.png" 26 336
python3 stitch.py "$O/월_16_OpenAI도움말_모델_이름_읽는_법.png" "$C/p_model.jpg:34:150" "$C/p_model.jpg:476:796"
python3 stitch.py "$O/월_17_OpenAI도움말_GPTs_종료_공지.png" "$C/p_gpts.jpg:226:326" "$C/p_gpts.jpg:402:516"
python3 shot.py p_18.html "$O/월_18_도식_GPT_ChatGPT_GPTs.png" 1080
python3 shot.py p_19.html "$O/월_19_도식_정리.png" 1080
