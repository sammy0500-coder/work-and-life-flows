#!/usr/bin/env python3
"""Simple server for Work and Life Flows."""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

PORT = 3000
FRONTEND_FILE = "frontend/standalone.html"

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.path = f"/{FRONTEND_FILE}"
        return super().do_GET()

def main():
    os.chdir(Path(__file__).parent)

    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"Frontend: {url}")
        print(f"Backend:  http://localhost:8000")
        print("Press Ctrl+C to stop")

        webbrowser.open(url)

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")

if __name__ == "__main__":
    main()
