#!/bin/bash
# 화요일(12/29) 글의 도식과 공식 자료 캡처를 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_tue9.py, 터미널 화면(15, 17)은 mk_tue9_term.py
set -e
O=/home/claude/out/tue; C=/home/claude/work/cap9
python3 dia_tue9.py
python3 shot.py q_02.html "$O/화_02_도식_디코더_쪽만_가져왔다.png" 1080
python3 crop.py "$C/q_paper2.jpg" "$O/화_03_OpenAI논문_Transformer를_골랐다.png" 197 340
python3 crop.py "$C/q_attn3.jpg" "$O/화_04_Transformer논문_인코더와_디코더.png" 58 180
python3 shot.py q_04.html "$O/화_05_도식_읽는_쪽과_쓰는_쪽.png" 1080
python3 crop.py "$C/q_attn3.jpg" "$O/화_06_Transformer논문_디코더_층과_mask.png" 556 760
python3 stitch.py "$O/화_07_OpenAI논문_decoder-only.png" "$C/p_paper3b.jpg:302:373" "$C/p_paper5b.png:42:101"
python3 shot.py q_06.html "$O/화_08_도식_GPT의_블록.png" 1080
python3 stitch.py "$O/화_09_Liu논문_인코더를_뺀_설명.png" "$C/q_ref34.png:12:54" "$C/q_liu.png:36:152"
python3 shot.py q_10.html "$O/화_10_도식_번역은_두_줄_GPT는_한_줄.png" 1080
python3 stitch.py "$O/화_11_OpenAI논문_입력을_한_줄로.png" "$C/q_paper4b.jpg:70:159" "$C/q_paper4b.jpg:192:262" "$C/q_paper4b.jpg:336:372"
python3 shot.py q_16.html "$O/화_12_도식_학습할_때와_만들_때.png" 1080
python3 stitch.py "$O/화_13_GPT-2_공개_코드_mask.png" "$C/q_gpt2code.jpg:150:332" "$C/q_gpt2code.jpg:650:792"
python3 crop.py "$C/q_torch.jpg" "$O/화_14_PyTorch문서_causal_mask.png" 130 350
python3 shot.py q_14.html "$O/화_16_실행값_mask는_오른쪽_위를_0으로.png" 1080
python3 crop.py "$C/p_bert.jpg" "$O/화_18_BERT논문_한_방향의_한계.png" 310 508
python3 shot.py q_18.html "$O/화_19_도식_정리.png" 1080
