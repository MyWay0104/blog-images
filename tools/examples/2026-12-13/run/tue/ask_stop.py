import requests

try:
    response = requests.post(
        "http://127.0.0.1:8000/summarize",
        json={"note": "달리기를 다룬 에세이"},
        timeout=120,
    )
    print(response.json())
except KeyboardInterrupt:
    print("기다리는 중에 멈췄습니다.")
