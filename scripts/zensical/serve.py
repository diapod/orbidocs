"""Serve a completed Classic build on loopback with its real error page."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from socketserver import TCPServer


class Server(ThreadingHTTPServer):
    # No reverse lookup for a known numeric loopback address.
    server_bind = TCPServer.server_bind


class Handler(SimpleHTTPRequestHandler):
    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        content = (Path(self.directory) / "404.html").read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(content)

    def list_directory(self, path):
        self.send_error(404)


def server(site, port):
    for name in ("index.html", "404.html", "sitemap.xml", "search/search_index.json"):
        if not (site / name).is_file():
            raise ValueError(f"Incomplete build: {name}")
    return Server(("127.0.0.1", port), partial(Handler, directory=site))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8001)
    args = parser.parse_args()
    with server(Path("output/html-zensical"), args.port) as http:
        host, port = http.server_address
        print(f"Serving Classic at http://{host}:{port}/", flush=True)
        try:
            http.serve_forever()
        except KeyboardInterrupt:
            pass
