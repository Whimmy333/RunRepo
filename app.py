"""RunRepo web page. Run: python app.py, then open http://localhost:8000"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from common import need
from runner import race

PORT = 8000
PAGE = Path(__file__).with_name("index.html")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parts = urlparse(self.path)
        if parts.path == "/":
            body = PAGE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
        elif parts.path == "/run":
            # Other websites must not be able to start runs and spend your credits.
            if self.headers.get("Sec-Fetch-Site", "same-origin") != "same-origin":
                self.send_error(403)
                return
            self.stream(parse_qs(parts.query).get("url", [""])[0])
        else:
            self.send_error(404)

    def stream(self, url):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        events = race(url)
        try:
            for item in events:
                self.wfile.write(f"data: {json.dumps(item)}\n\n".encode())
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError):
            pass
        finally:
            events.close()  # stops the race if the browser left early

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    for name in ("DAYTONA_API_KEY", "NOSANA_API_KEY", "NOSANA_MODEL"):
        need(name)  # stop now with a clear message, not in the middle of a run
    print(f"RunRepo: http://localhost:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
