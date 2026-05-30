from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote


class PortfolioHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        request_path = unquote(self.path.split("?", 1)[0])
        if request_path.startswith("/downloads/"):
            filename = Path(request_path).name
            self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
            self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8765), PortfolioHandler)
    print("Portfolio listo en http://127.0.0.1:8765/index.html")
    server.serve_forever()
