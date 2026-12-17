"""Local HTTP server: page + JSON API on 127.0.0.1:10100 only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import DEMO_BUOYS, monitor
from .web import PAGINA_HTML

PORTA = 10100


class Handler(BaseHTTPRequestHandler):
    def _json(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            data = PAGINA_HTML.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1010", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, monitor(DEMO_BUOYS))
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path not in ("/api/monitor", "/api/monitorar"):
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length) or b"{}")
            buoys = payload["buoys"]
            if not buoys:
                raise ValueError("empty")
            self._json(200, monitor(buoys))
        except Exception:
            self._json(400, {"error": 'expected {"buoys":[...]}'})

    def log_message(self, *args):  # quiet
        pass


def serve():
    print(f"ARA 1010 Ocean Monitor at http://127.0.0.1:{PORTA} (local only)")
    HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
