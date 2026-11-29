# 529를 흉내 내는 로컬 테스트 서버 (실제 Claude API가 아니다)
# 사용법: python fake_api.py --fail 3                    처음 3번은 529, 그 뒤로 200
#         python fake_api.py --fail 99                   계속 529
#         python fake_api.py --fail 1 --retry-after 2    529에 retry-after: 2 헤더를 붙인다
#         python fake_api.py --fail 99 --no-retry        529에 x-should-retry: false 헤더를 붙인다
import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

parser = argparse.ArgumentParser()
parser.add_argument("--fail", type=int, default=3)
parser.add_argument("--retry-after", type=int, default=None)
parser.add_argument("--no-retry", action="store_true")
parser.add_argument("--port", type=int, default=8529)
args = parser.parse_args()

count = 0  # 지금까지 받은 요청 수


class Handler(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        global count
        count += 1
        self.rfile.read(int(self.headers.get("content-length", 0)))  # 요청 본문은 읽고 버린다
        if count <= args.fail:
            # Claude API 오류 응답과 같은 모양: type / error.type / error.message / request_id
            body = {
                "type": "error",
                "error": {"type": "overloaded_error", "message": "(local test) overloaded"},
                "request_id": f"req_test_{count:04d}",
            }
            self.send_response(529)
            if args.retry_after is not None:
                self.send_header("retry-after", str(args.retry_after))
            if args.no_retry:
                self.send_header("x-should-retry", "false")
        else:
            body = {
                "type": "message",
                "content": [{"type": "text", "text": "(local test) 요약 결과가 들어오는 자리"}],
            }
            self.send_response(200)
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a) -> None:  # 서버 쪽 접속 로그는 끈다
        pass


HTTPServer(("127.0.0.1", args.port), Handler).serve_forever()
