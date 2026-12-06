# 목요일(12/10) 글의 터미널 화면: /work/reading-notes-replicas 에서 Docker Engine 29.9.3으로 실제 실행한 출력을 옮긴다
# (Kubernetes가 아니라 Docker 컨테이너와 작은 프록시로 구조를 흉내 낸 실험)
from term6 import term
O='/home/claude/out/thu/'
term('d_05',O+'목_05_터미널_네트워크를_같이_쓰는_컨테이너.png',[
 ('서버 컨테이너 · 127.0.0.1에서만 기다린다',[
  '$ docker run -d --name pod-main --hostname reading-pod -e HOST=127.0.0.1 reading-notes:2.0',
  'c1fd7fe4bf33a6ce40c0d4b8b7c83b0cfbfc938ee53e41ff32e91d5b1cf32ed1',
  '$ docker logs pod-main',
  '!replica reading-pod listening on 127.0.0.1:8000'],16),
 ('네트워크를 따로 쓰는 컨테이너에서 요청',[
  '$ docker run --rm reading-notes:2.0 /replica fetch http://127.0.0.1:8000/who',
  '요청한 쪽 이름: 3740cc3786fb',
  '!bad 요청 실패: Get "http://127.0.0.1:8000/who": dial tcp 127.0.0.1:8000: connect: connection refused'],15.2),
 ('네트워크를 같이 쓰는 컨테이너에서 요청',[
  '$ docker run --rm --network container:pod-main reading-notes:2.0 /replica fetch http://127.0.0.1:8000/who',
  '!요청한 쪽 이름: reading-pod',
  '!ok 응답: {"served_by":"reading-pod"}'],15.2)],fs=16)
term('d_10',O+'목_10_터미널_다섯_명의_요청_스무_건.png',[
 ('복제본 셋과 그 앞의 프록시',[
  "$ docker ps --format 'table {{.Names}}\\t{{.Image}}\\t{{.Status}}\\t{{.Ports}}'",
  'NAMES     IMAGE               STATUS        PORTS',
  'notes-3   reading-notes:2.0   Up 1 second   0.0.0.0:8003->8000/tcp',
  'notes-2   reading-notes:2.0   Up 1 second   0.0.0.0:8002->8000/tcp',
  'notes-1   reading-notes:2.0   Up 1 second   0.0.0.0:8001->8000/tcp',
  '$ ./lb-bin 9000 http://127.0.0.1:8001 http://127.0.0.1:8002 http://127.0.0.1:8003',
  'lb listening on 127.0.0.1:9000, backends: [http://127.0.0.1:8001 http://127.0.0.1:8002 http://127.0.0.1:8003]'],15.2),
 ('사용자 5명이 동시에 4번씩 요청',[
  '$ python3 users.py http://localhost:9000/who',
  '사용자 1: notes-3 → notes-3 → notes-2 → notes-3',
  '사용자 2: notes-1 → notes-1 → notes-3 → notes-2',
  '사용자 3: notes-1 → notes-1 → notes-3 → notes-1',
  '사용자 4: notes-2 → notes-2 → notes-1 → notes-2',
  '사용자 5: notes-2 → notes-3 → notes-2 → notes-1',
  '!ok 요청 20건 모두 응답 (0.08초)',
  '  notes-1: 7건',
  '  notes-2: 7건',
  '  notes-3: 6건'],19)],fs=18)
term('d_11',O+'목_11_터미널_컨테이너_하나에_동시_요청.png',[
 ('컨테이너 하나(notes-1)에 1초짜리 요청 5개를 동시에',[
  '$ python3 slow5.py http://localhost:8001/slow',
  '요청 1: notes-1 가 1.03초 만에 응답',
  '요청 2: notes-1 가 1.02초 만에 응답',
  '요청 3: notes-1 가 1.02초 만에 응답',
  '요청 4: notes-1 가 1.02초 만에 응답',
  '요청 5: notes-1 가 1.02초 만에 응답',
  '!ok 5건 전체 1.03초'],20)],fs=20)
term('d_13',O+'목_13_터미널_방문_횟수_두_가지.png',[
 ('방문 횟수를 각자 메모리에 둘 때',[
  '$ for i in 1 2 3 4 5 6; do curl -sS http://localhost:9000/visit; done',
  '{"count":1,"kept_in":"내 메모리","served_by":"notes-3"}',
  '{"count":1,"kept_in":"내 메모리","served_by":"notes-1"}',
  '{"count":1,"kept_in":"내 메모리","served_by":"notes-2"}',
  '!bad {"count":2,"kept_in":"내 메모리","served_by":"notes-3"}',
  '!bad {"count":2,"kept_in":"내 메모리","served_by":"notes-1"}',
  '!bad {"count":2,"kept_in":"내 메모리","served_by":"notes-2"}'],18),
 ('방문 횟수를 바깥 저장소 하나에 둘 때',[
  '$ for i in 1 2 3 4 5 6; do curl -sS http://localhost:9000/visit; done',
  '{"count":1,"kept_in":"바깥 저장소","served_by":"notes-1"}',
  '{"count":2,"kept_in":"바깥 저장소","served_by":"notes-2"}',
  '{"count":3,"kept_in":"바깥 저장소","served_by":"notes-3"}',
  '{"count":4,"kept_in":"바깥 저장소","served_by":"notes-1"}',
  '{"count":5,"kept_in":"바깥 저장소","served_by":"notes-2"}',
  '!ok {"count":6,"kept_in":"바깥 저장소","served_by":"notes-3"}'],18)],fs=18)
term('d_14',O+'목_14_터미널_복제본_하나를_지웠을_때.png',[
 ('복제본 하나를 지운다',[
  '$ docker rm -f notes-2',
  'notes-2',
  "$ docker ps --format 'table {{.Names}}\\t{{.Status}}\\t{{.Ports}}'",
  'NAMES     STATUS          PORTS',
  'notes-3   Up 11 seconds   0.0.0.0:8003->8000/tcp',
  'notes-1   Up 11 seconds   0.0.0.0:8001->8000/tcp',
  'store     Up 11 seconds   8000/tcp'],17),
 ('같은 요청을 세 번 (상태 코드와 본문)',[
  '!ok 200  {"served_by":"notes-1"}',
  '!bad 502',
  '!ok 200  {"served_by":"notes-3"}'],19),
 ('프록시에 남은 기록',[
  '!bad http: proxy error: dial tcp 127.0.0.1:8002: connect: connection refused'],17)],fs=18)
