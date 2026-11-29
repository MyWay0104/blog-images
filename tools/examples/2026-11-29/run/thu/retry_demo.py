# 529를 받으면 기다렸다가 다시 보내는 예제 (SDK 없이 직접 호출하는 경우)
import random
import time

import requests

URL = "http://127.0.0.1:8529/v1/messages"  # 로컬 테스트 서버 (fake_api.py)
MAX_RETRIES = 4       # 재시도 한도: 처음 1번 + 재시도 4번 = 최대 5번
INITIAL_DELAY = 0.5   # 첫 대기 시간(초)
MAX_DELAY = 8.0       # 대기 시간 상한(초)
rng = random.Random(529)  # 글에 실을 결과가 매번 같도록 씨앗을 고정했다


def should_retry(resp: requests.Response) -> bool:
    """다시 보내도 되는 응답인지 판단한다."""
    flag = resp.headers.get("x-should-retry")
    if flag == "true":
        return True
    if flag == "false":
        return False
    return resp.status_code in (408, 409, 429) or resp.status_code >= 500


def wait_seconds(retry_no: int, retry_after: str | None) -> tuple[float, str]:
    """몇 초 기다릴지 정한다. 서버가 알려 주면 그대로, 아니면 지수 백오프와 무작위 지연."""
    if retry_after is not None:
        return float(retry_after), "서버가 알려 준 시간"
    base = min(INITIAL_DELAY * pow(2.0, retry_no), MAX_DELAY)  # 0.5 → 1 → 2 → 4 → 8
    return base * (1 - 0.25 * rng.random()), f"기준 {base:g}초"


def ask(payload: dict) -> dict:
    start = time.monotonic()
    for retry_no in range(MAX_RETRIES + 1):
        resp = requests.post(URL, json=payload, timeout=10)
        t = time.monotonic() - start
        if resp.status_code == 200:
            print(f"[{t:5.2f}s] 시도 {retry_no + 1}: 200 성공")
            return resp.json()
        err = resp.json()
        what = f"{resp.status_code} {err['error']['type']} ({err['request_id']})"
        print(f"[{t:5.2f}s] 시도 {retry_no + 1}: {what}")
        if not should_retry(resp):
            raise RuntimeError(f"다시 보내지 않는 오류입니다: {what}")
        if retry_no == MAX_RETRIES:
            raise RuntimeError(f"재시도 {MAX_RETRIES}번을 모두 썼습니다: {what}")
        sec, why = wait_seconds(retry_no, resp.headers.get("retry-after"))
        print(f"          {sec:.2f}초 기다립니다 ({why})")
        time.sleep(sec)
    raise AssertionError("여기까지 오지 않는다")


result = ask({
    "model": "test",
    "max_tokens": 100,
    "messages": [{"role": "user", "content": "독서 노트를 세 줄로 요약해 줘"}],
})
print(result["content"][0]["text"])
