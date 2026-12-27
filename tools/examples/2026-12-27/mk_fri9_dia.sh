#!/bin/bash
# 금요일(2027-01-01) 글의 도식과 공식 문서 캡처를 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_fri9.py, 터미널 화면(07, 08, 13, 16, 18)은 mk_fri9_term.py
set -e
O=/home/claude/out/fri; C=/home/claude/work/cap9; X=/work/reading-notes-contrast/dist
for f in $X/*.png; do cp "$f" "t_shot_$(basename $f)"; done
python3 dia_fri9.py
python3 shot.py t_02.html "$O/금_02_도식_명암비_한눈에.png" 1080
python3 crop.py "$C/t_w3c_143.jpg" "$O/금_03_W3C문서_1.4.3_Contrast_Minimum.png" 55 432 30 765
python3 crop.py "$C/t_w3c_cr.jpg" "$O/금_04_W3C문서_contrast_ratio_정의.png" 12 242 30 765
python3 crop.py "$C/t_w3c_rl.jpg" "$O/금_05_W3C문서_relative_luminance_정의.png" 12 668 30 765
python3 shot.py t_06.html "$O/금_06_도식_계산_네_단계.png" 1080
# 09: 이어지는 두 화면을 틈 없이 잇는다. t_w3c_under2는 t_w3c_under1에서 330px 더 내린 화면이라, under1의 528번째 줄이 under2의 198번째 줄이다
python3 - "$C/t_w3c_under1.jpg" "$C/t_w3c_under2.jpg" "$O/금_09_W3C문서_반올림하지_않는다.png" <<'PY'
import sys
from PIL import Image
a = Image.open(sys.argv[1]).convert('RGB').crop((0, 6, 765, 528))
b = Image.open(sys.argv[2]).convert('RGB').crop((0, 198, 765, 584))
out = Image.new('RGB', (765, a.height + b.height))
out.paste(a, (0, 0)); out.paste(b, (0, a.height)); out.save(sys.argv[3]); print(sys.argv[3], out.size)
PY
python3 shot.py t_10.html "$O/금_10_실제_화면_회색_글자_세_가지.png" 1080
python3 crop.py "$C/t_contrast_all.jpg" "$O/금_11_tweakcn_Contrast_Checker.png" 62 758 142 1038
python3 crop.py "$C/t_contrast_issues.jpg" "$O/금_12_tweakcn_Contrast_Checker_Issues.png" 62 758 142 1038
python3 crop.py "$C/t_w3c_1411.jpg" "$O/금_14_W3C문서_1.4.11_Non-text_Contrast.png" 55 388 30 765
python3 crop.py "$C/t_w3c_1411_boundary.jpg" "$O/금_15_W3C문서_Boundaries.png" 8 462
python3 shot.py t_17.html "$O/금_17_실제_화면_여섯_조합.png" 1080
python3 shot.py t_19.html "$O/금_19_실제_화면_버튼_바탕색_후보.png" 1080
python3 shot.py t_20.html "$O/금_20_도식_정리.png" 1080
