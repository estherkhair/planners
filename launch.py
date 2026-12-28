"""Offline launcher; only serves the seven local HTML files on loopback."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Timer
import webbrowser

ROOT = Path(__file__).resolve().parent
PORT = 8765
FILES = {"/", "/index.html", "/lifestyle.html", "/financial.html",
         "/career.html", "/wellness.html", "/fitness.html", "/folio.html"}

class LocalHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def do_GET(self):
        if self.path.split("?", 1)[0] not in FILES:
            self.send_error(404)
            return
        super().do_GET()
    def do_HEAD(self):
        if self.path.split("?", 1)[0] not in FILES:
            self.send_error(404)
            return
        super().do_HEAD()

if __name__ == "__main__":
    url = f"http://127.0.0.1:{PORT}/"
    try:
        with ThreadingHTTPServer(("127.0.0.1", PORT), LocalHandler) as server:
            print(f"Open {url} in your normal browser. Press Ctrl+C to stop.")
            Timer(0.3, lambda: webbrowser.open(url)).start()
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
    except OSError as exc:
        print(f"Could not start the local launcher: {exc}")
        print("Close any other app using port 8765, then try again.")
