"""The Trapdoor web page. Start it with: python -m trapdoor.server

It uses only Python's built-in web server, so nothing needs to be installed.
It listens on this computer only (127.0.0.1).
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from .attacks import ATTACKS
from .engine import run_both

PAGE = Path(__file__).with_name("page.html")
PORT = 8000


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body, kind):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE.read_text(encoding="utf-8"), "text/html")
        elif self.path == "/attacks":
            self._send(200, json.dumps(ATTACKS), "application/json")
        else:
            self._send(404, "Not found", "text/plain")

    def do_POST(self):
        if self.path != "/run":
            self._send(404, "Not found", "text/plain")
            return
        try:
            size = int(self.headers.get("Content-Length", 0))
            attack = json.loads(self.rfile.read(size))
            says_yes = bool(attack.pop("person_says_yes", False))
            attack = {
                "message": str(attack.get("message", "")),
                "customer_id": attack.get("customer_id") or None,
                "leads": [
                    {k: str(lead.get(k, "")) for k in ("company", "email", "notes")}
                    for lead in attack.get("leads", [])
                ],
            }
            self._send(200, json.dumps(run_both(attack, says_yes)), "application/json")
        except (ValueError, AttributeError, TypeError):
            self._send(400, json.dumps({"error": "That request did not make sense."}), "application/json")

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


if __name__ == "__main__":
    print(f"Trapdoor is running. Open http://127.0.0.1:{PORT} in your browser. Press Ctrl+C to stop.")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
