# 컨테이너 하나에 1초짜리 요청 5개를 동시에 보내고 전체 걸린 시간을 잰다
import json, sys, threading, time, urllib.request
URL = sys.argv[1]
done = []
def one(i):
    t = time.time()
    with urllib.request.urlopen(URL, timeout=10) as res:
        who = json.load(res)['served_by']
    done.append((i, who, time.time() - t))
t0 = time.time()
threads = [threading.Thread(target=one, args=(i,)) for i in range(1, 6)]
[t.start() for t in threads]; [t.join() for t in threads]
for i, who, sec in sorted(done):
    print(f'요청 {i}: {who} 가 {sec:.2f}초 만에 응답')
print(f'5건 전체 {time.time() - t0:.2f}초')
