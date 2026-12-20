#!/bin/bash
# 수요일(12/23) 글의 도식, 공식 저장소 캡처, 실행 결과 그림을 원고 순서의 파일 이름으로 만든다. 썸네일(01)은 th_wed8.py, 터미널 화면(10, 11)은 mk_wed8_term.py
set -e
O=/home/claude/out/wed; C=/home/claude/work/cap8; R=/work/reading-notes-svg
python3 shot.py m_02.html "$O/수_02_도식_네_가지_코드.png" 1080
python3 crop.py "$C/m_overview.jpg" "$O/수_03_QwenSVG저장소_README_Overview.png" 120 612
python3 shot.py m_04.html "$O/수_04_도식_숫자_덩어리와_코드.png" 1080
python3 shot.py m_05.html "$O/수_05_실제화면_직접_쓴_SVG를_브라우저가_그린_것.png" 1080
python3 crop.py "$C/m_audio1.jpg" "$O/수_06_QwenSVG저장소_README_Audio.png" 120 586
python3 crop.py "$C/m_audio2.jpg" "$O/수_07_QwenSVG저장소_README_Windowing.png" 118 546
python3 crop.py "$C/m_audio3.jpg" "$O/수_08_QwenSVG저장소_README_Coefficients.png" 118 572
python3 shot.py m_09.html "$O/수_09_도식_cosine_한_줄을_읽는_법.png" 1080
cp "$R/wave.png" "$O/수_12_그림_원래_파형과_되돌린_파형.png"
python3 shot.py m_13.html "$O/수_13_도식_아홉_가지_작업.png" 1080
python3 - <<'PY'
from PIL import Image
im=Image.open('/home/claude/work/cap8/m_repo.jpg').convert('RGB')
W,H=765,392
s=Image.new('RGB',(W,H),'white')
s.paste(im.crop((16,110,487,236)),(16,14))
s.paste(im.crop((500,0,765,392)),(500,0))
s.save('/home/claude/out/wed/수_14_QwenSVG저장소_파일_목록.png'); print('repo composite',s.size)
PY
python3 crop.py "$C/m_conclusion.jpg" "$O/수_15_QwenSVG저장소_README_Conclusion.png" 120 536
python3 shot.py m_16.html "$O/수_16_정리카드.png" 1080
