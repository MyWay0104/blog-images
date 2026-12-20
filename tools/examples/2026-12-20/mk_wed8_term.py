# 수요일(12/23) 글의 터미널 화면: /work/reading-notes-svg 에서 실제로 실행한 check_formulas.py, mdct_toy.py, render_svg.py 의 출력을 옮긴다 (Python 3.13.18, numpy 2.5.3, Chromium 158.0.8127.36, 리눅스)
from term6 import term
O='/home/claude/out/wed/'
term('m_10',O+'수_10_터미널_보고서의_숫자_검산.png',[
 ('보고서와 README의 숫자를 식으로 다시 계산한다 · check_formulas.py',[
  '$ python3 check_formulas.py',
  '홉 32 ms / 창 64 ms',
  '!ok bin  21 -> 335.9 Hz',
  '!ok bin  44 -> 695.3 Hz',
  '!ok bin  66 -> 1039.1 Hz',
  'bin  27 -> 429.7 Hz',
  '!q=3을 q=6으로 바꾸면 크기가 4.00 배',
  'q=9, gain -20 dB의 크기: 0.1000',
  '샘플 73168개 = 4.573 초'],20)],fs=20)
term('m_11',O+'수_11_터미널_소리를_정수로_적었다가_되돌리기.png',[
 ('보고서의 식 (2)와 (3)을 numpy로 옮긴 예제 · mdct_toy.py',[
  '$ python3 mdct_toy.py',
  '샘플 16000개 -> 프레임 33개 x bin 512개',
  '!ok 양자화 없이 되돌리기: SNR 260.4 dB',
  '프레임마다  4개만 정수로 적기: 적은 숫자  165개, SNR  16.8 dB',
  '!프레임마다  8개만 정수로 적기: 적은 숫자  297개, SNR  18.9 dB',
  '프레임마다 16개만 정수로 적기: 적은 숫자  561개, SNR  20.2 dB',
  '프레임 3 (시작 0.064s): gainDb="-7" bins="26:-2 27:-6 28:-9 29:3 30:-1 41:6 42:3 43:-3"'],15.5)],fs=15.5)
