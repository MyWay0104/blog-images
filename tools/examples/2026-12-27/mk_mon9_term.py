# 월요일(12/28) 글의 터미널 화면: /work/reading-notes-gpt 에서 실제로 실행한 next_word.py 의 출력을 옮긴다 (Python 3.13.18, 리눅스, 2026-12-27 실행)
from term6 import term
O='/home/claude/out/mon/'
term('p_12',O+'월_12_터미널_다음_단어_표로_문장_잇기.png',[
 ('노트에 있던 문장이 그대로 나온 경우 · 시작 단어 "오늘은"',[
  '$ python next_word.py 오늘은',
  '배운 문장 5개, 표에 있는 단어 12개',
  '  오늘은 다음 -> 소설을 1, 시집을 1',
  '  소설을 다음 -> 읽고 2',
  '  읽고 다음 -> 문장을 3, 느낌을 2',
  '  문장을 다음 -> 옮겨 3',
  '  옮겨 다음 -> 적었다 3',
  '  적었다 다음 -> <끝> 5',
  '만든 문장: 오늘은 소설을 읽고 문장을 옮겨 적었다',
  '!ok 노트에 있던 문장인가: True',
 ]),
 ('노트에 없던 문장이 만들어진 경우 · 시작 단어 "어제는"',[
  '$ python next_word.py 어제는',
  '배운 문장 5개, 표에 있는 단어 12개',
  '  어제는 다음 -> 수필을 1',
  '  수필을 다음 -> 읽고 2',
  '!  읽고 다음 -> 문장을 3, 느낌을 2',
  '  문장을 다음 -> 옮겨 3',
  '  옮겨 다음 -> 적었다 3',
  '  적었다 다음 -> <끝> 5',
  '만든 문장: 어제는 수필을 읽고 문장을 옮겨 적었다',
  '!bad 노트에 있던 문장인가: False',
 ]),
],fs=21)
term('p_14',O+'월_14_터미널_표에_없는_단어로_시작하면.png',[
 ('배운 적 없는 단어 · 시작 단어 "내일은"',[
  '$ python next_word.py 내일은',
  '배운 문장 5개, 표에 있는 단어 12개',
  'Traceback (most recent call last):',
  '  File "/work/reading-notes-gpt/next_word.py", line 52, in <module>',
  '    words = generate(table, sys.argv[1])',
  '  File "/work/reading-notes-gpt/next_word.py", line 37, in generate',
  '    raise ValueError(f"표에 없는 단어입니다: {start}")',
  '!bad ValueError: 표에 없는 단어입니다: 내일은',
 ]),
],fs=21)
