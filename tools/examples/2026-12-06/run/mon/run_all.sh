#!/bin/bash
# 월요일 글 실행 기록: 같은 폴더를 127.0.0.1과 0.0.0.0 두 가지로 열어 본다
cd /work/reading-notes
echo "### 1) 127.0.0.1로만 듣는 서버"
python3 -u -m http.server 8000 --bind 127.0.0.1 > /tmp/srv1.log 2>&1 &
P1=$!; sleep 1
echo '$ curl -i http://localhost:8000/notes.json'; curl -sS -i http://localhost:8000/notes.json; echo
echo '$ lsof -iTCP:8000 -sTCP:LISTEN -n -P'; lsof -iTCP:8000 -sTCP:LISTEN -n -P
echo '$ curl -i http://192.0.2.2:8000/notes.json'; curl -sS -i http://192.0.2.2:8000/notes.json; echo "(exit $?)"
echo "--- 브라우저로 두 가지 방식"; (cd /home/claude/work/wk/run6/mon && python3 open_two_ways.py)
kill $P1; sleep 0.5; echo "--- 서버 로그"; cat /tmp/srv1.log
echo; echo "### 2) 0.0.0.0으로 듣는 서버"
python3 -u -m http.server 8000 --bind 0.0.0.0 > /tmp/srv2.log 2>&1 &
P2=$!; sleep 1
echo '$ lsof -iTCP:8000 -sTCP:LISTEN -n -P'; lsof -iTCP:8000 -sTCP:LISTEN -n -P
echo '$ curl -i http://192.0.2.2:8000/notes.json'; curl -sS -i http://192.0.2.2:8000/notes.json; echo "(exit $?)"
echo '$ curl -s -o /dev/null -w "%{http_code}\n" http://localhost:8000/notes.json'; curl -s -o /dev/null -w "%{http_code}\n" http://localhost:8000/notes.json
kill $P2; sleep 0.5; echo "--- 서버 로그"; cat /tmp/srv2.log
echo; echo "### 3) --bind 없이"
python3 -u -m http.server 8000 > /tmp/srv3.log 2>&1 &
P3=$!; sleep 1; lsof -iTCP:8000 -sTCP:LISTEN -n -P; kill $P3; sleep 0.5; cat /tmp/srv3.log
echo; echo "### 4) 서버를 끈 뒤"
echo '$ curl -i http://localhost:8000/notes.json'; curl -sS -i http://localhost:8000/notes.json; echo "(exit $?)"
