import requests

response = requests.post(
    "http://127.0.0.1:8000/summarize",
    json={"note": "달리기를 다룬 에세이"},
    timeout=5,
)
print(response.json())
