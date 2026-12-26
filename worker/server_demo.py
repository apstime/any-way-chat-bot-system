# Локальный тестовый сервер для воркера бота official test.
# Запуск: py server_demo.py --port 8765
# В сценарии «название» адрес сервера берётся из option trigger сценария web.

import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/ping"):
            payload = {"pong": True, "message": "сервер ответил: pong", "name": "Аня"}
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(404)
        self.end_headers()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--host", default="127.0.0.1")
    args = ap.parse_args()
    print(f"official test worker demo server: http://{args.host}:{args.port}/ping")
    HTTPServer((args.host, args.port), Handler).serve_forever()
