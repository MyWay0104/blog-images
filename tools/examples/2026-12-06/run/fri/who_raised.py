# 오류에 연결된 원인을 거슬러 올라가며, 그 오류를 정의한 모듈과 오류의 이름을 출력한다
# 연습용 서버(fake_server.py)가 켜져 있어야 한다. 글에는 결과만 적고 이 코드는 싣지 않았다
import httpx2

try:
    httpx2.get("http://127.0.0.1:8010/notes")
except Exception as error:
    while error is not None:
        print(type(error).__module__, type(error).__name__)
        error = error.__cause__ or error.__context__
