# 사용자 5명이 동시에 4번씩 요청을 보내고, 각 요청을 어느 컨테이너가 처리했는지 적는다
import json, sys, threading, time, urllib.request
URL = sys.argv[1]
USERS, TIMES = 5, 4
result = {u: [] for u in range(1, USERS + 1)}
def user(u):
    for _ in range(TIMES):
        with urllib.request.urlopen(URL, timeout=5) as res:
            result[u].append(json.load(res)['served_by'])
        time.sleep(0.01)
t0 = time.time()
threads = [threading.Thread(target=user, args=(u,)) for u in result]
[t.start() for t in threads]; [t.join() for t in threads]
elapsed = time.time() - t0
for u, names in result.items():
    print(f'사용자 {u}: ' + ' → '.join(names))
flat = [n for names in result.values() for n in names]
print(f'요청 {len(flat)}건 모두 응답 ({elapsed:.2f}초)')
for name in sorted(set(flat)):
    print(f'  {name}: {flat.count(name)}건')
