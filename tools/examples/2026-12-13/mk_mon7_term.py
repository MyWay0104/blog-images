# 월요일(12/14) 글의 터미널 화면: /work/reading-notes-py 와 /work/lab 에서 실제로 실행한 출력을 옮긴다 (Python 3.13.18, uv 0.11.32)
# 번호는 원고 순서: 04 직접 실행과 import, 06 한 줄을 넣은 뒤, 07 uv init, 09 __init__.py 유무, 11 패키지 실행, 12 http.server와 venv
from term6 import term
O='/home/claude/out/mon/'
term('f_04',O+'월_04_터미널_직접_실행과_import.png',[
 ('notes.py를 직접 실행',[
  '$ python3 notes.py',
  '!notes.py 실행 중, __name__ = __main__',
  '확인용 합계: 600'],19),
 ('report.py를 실행 (안에서 notes를 import한다)',[
  '$ python3 report.py',
  '!ok notes.py 실행 중, __name__ = notes',
  '!bad 확인용 합계: 600',
  'report.py 실행 중, __name__ = __main__',
  '이번 달 합계: 200',
  '# 위의 두 줄은 notes.py 맨 아래 코드가 import될 때 실행되어 나온 것이다'],19)],fs=19)
term('f_06',O+'월_06_터미널_한_줄을_넣은_뒤.png',[
 ('notes.py를 직접 실행: 확인용 코드가 실행된다',[
  '$ python3 notes.py',
  '!ok 확인용 합계: 600'],19),
 ('report.py를 실행: 확인용 코드가 실행되지 않는다',[
  '$ python3 report.py',
  'report.py 실행 중, __name__ = __main__',
  '이번 달 합계: 200'],19),
 ('-m으로 실행해도 직접 실행과 같다',[
  '$ python3 -m notes',
  '!ok 확인용 합계: 600',
  '$ python3 -c "import notes; print(notes.__name__)"',
  'notes'],19)],fs=19)
term('f_07',O+'월_07_터미널_uv_init이_만든_main_py.png',[
 ('uv로 새 프로젝트를 만들면 main.py가 생긴다',[
  '$ uv init reading-notes',
  'Initialized project `reading-notes` at `/work/lab/reading-notes`',
  '$ ls reading-notes',
  '!README.md  main.py  pyproject.toml',
  '$ cat reading-notes/main.py',
  'def main():',
  '    print("Hello from reading-notes!")',
  '',
  '',
  '!ok if __name__ == "__main__":',
  '!ok     main()'],18),
 ('파일 이름을 바꿔도 똑같이 실행된다',[
  '$ python3 main.py',
  'Hello from reading-notes!',
  '$ cp main.py hello.py',
  '$ python3 hello.py',
  '!Hello from reading-notes!'],18)],fs=18)
term('f_09',O+'월_09_터미널_init_py가_있을_때와_없을_때.png',[
 ('__init__.py가 있을 때',[
  '$ ls notes_tool',
  '__init__.py  __main__.py  core.py',
  '$ python3 -c "import notes_tool; print(notes_tool)"',
  '!ok __init__.py 실행, __name__ = notes_tool',
  "<module 'notes_tool' from '/work/reading-notes-py/notes_tool/__init__.py'>"],17),
 ('__init__.py를 빼면',[
  '$ ls notes_tool',
  '__main__.py  core.py',
  '$ python3 -c "import notes_tool; print(notes_tool)"',
  "!<module 'notes_tool' (namespace) from ['/work/reading-notes-py/notes_tool']>",
  '$ python3 -c "from notes_tool.core import total_pages; print(total_pages([1, 2]))"',
  '3'],17)],fs=17)
term('f_11',O+'월_11_터미널_패키지를_통째로_실행.png',[
 ('패키지 이름으로 실행: python -m',[
  '$ python3 -m notes_tool',
  '!ok __init__.py 실행, __name__ = notes_tool',
  '!__main__.py 실행, __name__ = __main__',
  '합계: 600'],18),
 ('import만 하면 __main__.py는 실행되지 않는다',[
  '$ python3 -c "import notes_tool"',
  '__init__.py 실행, __name__ = notes_tool'],18),
 ('__main__.py를 빼고 실행하면',[
  '$ python3 -m notes_tool',
  '__init__.py 실행, __name__ = notes_tool',
  '!bad /usr/local/bin/python3: No module named notes_tool.__main__;',
  "!bad 'notes_tool' is a package and cannot be directly executed",
  '# (한 줄로 나온 오류를 두 줄로 나눠 옮김)'],18)],fs=18)
term('f_12',O+'월_12_터미널_http_server와_venv.png',[
 ('http.server는 파일 하나짜리 모듈이다',[
  '$ python3 -c "import http.server; print(http.server.__file__)"',
  '!/usr/local/lib/python3.13/http/server.py',
  '$ ls /usr/local/lib/python3.13/http/',
  '__init__.py  __pycache__  client.py  cookiejar.py  cookies.py  server.py',
  '$ grep -n "__name__ == \'__main__\'" /usr/local/lib/python3.13/http/server.py',
  "!ok 1309:if __name__ == '__main__':",
  '$ python3 -m http',
  '!bad /usr/local/bin/python3: No module named http.__main__;',
  "!bad 'http' is a package and cannot be directly executed",
  '# (한 줄로 나온 오류를 두 줄로 나눠 옮김. http 폴더에는 __main__.py가 없다)'],16.5),
 ('venv는 __main__.py가 들어 있는 패키지다',[
  '$ ls /usr/local/lib/python3.13/venv/',
  '!ok __init__.py  __main__.py  __pycache__  scripts'],16.5)],fs=16.5)
