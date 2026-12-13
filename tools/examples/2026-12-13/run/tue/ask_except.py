import requests

try:
    response = requests.post(
        "http://127.0.0.1:8000/summarize",
        json={"note": "달리기를 다룬 에세이"},
        timeout=120,
    )
    print(response.json())
except Exception as error:
    print("오류를 잡았습니다:", type(error).__name__)
