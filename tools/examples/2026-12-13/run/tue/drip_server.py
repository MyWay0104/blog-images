import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers["Content-Length"])
        self.rfile.read(length)
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        for word in ["달리기를", "다룬", "에세이의", "요약", "끝"]:
            time.sleep(3)
            self.wfile.write((word + "\n").encode())
            self.wfile.flush()


ThreadingHTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
