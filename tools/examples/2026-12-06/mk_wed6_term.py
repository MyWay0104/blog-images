# 수요일(12/9) 글의 터미널 화면: /work/reading-notes-docker 에서 Docker Engine 29.9.3으로 실제 실행한 출력을 옮긴다
from term6 import term
O='/home/claude/out/wed/'
term('c_06',O+'수_06_터미널_이미지_만들기.png',[
 ('이미지 만들기 · docker build',[
  '$ docker build -t reading-notes:1.0 .',
  '#3 [internal] load build context',
  '#3 transferring context: 8.41MB 0.1s done',
  '!#4 [1/1] COPY notes-server /notes-server',
  '#4 DONE 0.0s',
  '#5 exporting to image',
  '!ok #5 naming to docker.io/library/reading-notes:1.0 done',
  '# (출력 가운데 일부만 옮김)'],18),
 ('만들어진 이미지 확인 · docker images',[
  '$ docker images',
  'IMAGE               ID             DISK USAGE   CONTENT SIZE   EXTRA',
  '!reading-notes:1.0   9006023d08a8       13.2MB         4.76MB'],18),
 ('이미지에 기록된 내용 · docker history',[
  '$ docker history reading-notes:1.0',
  'IMAGE          CREATED          CREATED BY                                   SIZE      COMMENT',
  '9006023d08a8   36 seconds ago   CMD ["/notes-server"]                        0B        buildkit.dockerfile.v0',
  '<missing>      36 seconds ago   EXPOSE [8000/tcp]                            0B        buildkit.dockerfile.v0',
  '<missing>      36 seconds ago   COPY notes-server /notes-server # buildkit   8.42MB    buildkit.dockerfile.v0'],15.5)],fs=18)
term('c_07',O+'수_07_터미널_컨테이너_실행.png',[
 ('컨테이너 실행 · docker run',[
  '$ docker run -d --name notes -p 8000:8000 reading-notes:1.0',
  '7a54ff3f77f54e401c79d6d46e54a855965202aa907f86e1395e4c1fe4b28f9a'],17),
 ('실행 중인 컨테이너 · docker ps',[
  '$ docker ps',
  'CONTAINER ID   IMAGE               COMMAND           CREATED         STATUS        PORTS                    NAMES',
  '!7a54ff3f77f5   reading-notes:1.0   "/notes-server"   2 seconds ago   Up 1 second   0.0.0.0:8000->8000/tcp   notes'],15),
 ('요청 보내기',[
  '$ curl -i http://localhost:8000/notes',
  '!ok HTTP/1.1 200 OK',
  'Content-Type: application/json; charset=utf-8',
  'Date: Sun, 06 Dec 2026 11:57:17 GMT',
  'Content-Length: 79',
  '',
  '[{"title": "달리기를 다룬 에세이"}, {"title": "파이썬 입문서"}]',
  '$ docker logs notes',
  'notes-server listening on 0.0.0.0:8000'],18)],fs=18)
term('c_08',O+'수_08_터미널_이미지_하나_컨테이너_둘.png',[
 ('같은 이미지로 컨테이너 하나 더',[
  '$ docker run -d --name notes2 -p 8001:8000 reading-notes:1.0',
  'a2b5fba9a7564423772d0f3da4bce2e1f8a8e55111a329e0f5681aa80792f2eb'],17),
 ('컨테이너는 둘',[
  '$ docker ps',
  'CONTAINER ID   IMAGE               COMMAND           CREATED         STATUS         PORTS                    NAMES',
  '!a2b5fba9a756   reading-notes:1.0   "/notes-server"   2 seconds ago   Up 1 second    0.0.0.0:8001->8000/tcp   notes2',
  '!7a54ff3f77f5   reading-notes:1.0   "/notes-server"   9 seconds ago   Up 8 seconds   0.0.0.0:8000->8000/tcp   notes'],15),
 ('이미지는 그대로 하나',[
  '$ docker images',
  'IMAGE               ID             DISK USAGE   CONTENT SIZE   EXTRA',
  '!ok reading-notes:1.0   9006023d08a8       13.2MB         4.76MB   U'],18)],fs=18)
term('c_14',O+'수_14_터미널_컨테이너_안의_주소.png',[
 ('서버가 127.0.0.1에서만 기다리게 하고 컨테이너를 실행',[
  '$ docker run -d --name notes-local -e HOST=127.0.0.1 -p 8002:8000 reading-notes:1.0',
  '4c3e461ad5d632c835b96ac19c138219c07e447808422cc267f83eed10019a1c',
  '$ docker logs notes-local',
  '!notes-server listening on 127.0.0.1:8000'],17),
 ('포트는 연결돼 있다고 나오는데',[
  '$ docker ps',
  'CONTAINER ID   IMAGE               COMMAND           CREATED          STATUS          PORTS                    NAMES',
  '!4c3e461ad5d6   reading-notes:1.0   "/notes-server"   2 seconds ago    Up 1 second     0.0.0.0:8002->8000/tcp   notes-local',
  'a2b5fba9a756   reading-notes:1.0   "/notes-server"   15 seconds ago   Up 14 seconds   0.0.0.0:8001->8000/tcp   notes2',
  '7a54ff3f77f5   reading-notes:1.0   "/notes-server"   22 seconds ago   Up 21 seconds   0.0.0.0:8000->8000/tcp   notes'],13.6),
 ('요청은 닿지 않는다',[
  '$ curl -i http://localhost:8002/notes',
  '!bad curl: (56) Recv failure: Connection reset by peer',
  '$ curl -s -o /dev/null -w "%{http_code}\\n" http://localhost:8000/notes',
  '!ok 200',
  '# 8000번 쪽은 0.0.0.0에서 기다리는 처음의 컨테이너'],18)],fs=18)
term('c_15',O+'수_15_터미널_컨테이너_지우기.png',[
 ('멈추고 지우기',[
  '$ docker stop notes notes2 notes-local',
  'notes',
  'notes2',
  'notes-local',
  '$ docker rm notes notes2 notes-local',
  'notes',
  'notes2',
  'notes-local'],18),
 ('컨테이너는 없어졌고',[
  '$ docker ps -a',
  'CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES',
  '$ curl -i http://localhost:8000/notes',
  '!bad curl: (7) Failed to connect to localhost port 8000 after 0 ms: Couldn\'t connect to server'],17.5),
 ('이미지는 남아 있다',[
  '$ docker images',
  'IMAGE               ID             DISK USAGE   CONTENT SIZE   EXTRA',
  '!ok reading-notes:1.0   9006023d08a8       13.2MB         4.76MB'],18)],fs=18)
