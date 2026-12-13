"""Keep-alive wrapper: serves a health endpoint on $PORT and supervises the
Hermes gateway (Telegram long polling) as a child process."""
import os
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8080"))


class Health(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"ok\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

    def log_message(self, *args):
        pass


def serve():
    ThreadingHTTPServer(("0.0.0.0", PORT), Health).serve_forever()


def supervise():
    while True:
        print("[supervisor] starting hermes gateway", flush=True)
        try:
            rc = subprocess.call(["hermes", "gateway", "run"])
        except Exception as exc:  # noqa: BLE001
            print(f"[supervisor] launch failed: {exc}", flush=True)
            rc = 1
        print(f"[supervisor] gateway exited rc={rc}; restarting in 10s", flush=True)
        time.sleep(10)


if __name__ == "__main__":
    threading.Thread(target=serve, daemon=True).start()
    print(f"[health] listening on 0.0.0.0:{PORT}", flush=True)
    supervise()
