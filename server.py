#!/usr/bin/env python3
# Intentionally vulnerable reflected XSS lab. Local testing only.
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query).get('q', [''])[0]
        # VULNERABLE: q reflected into HTML without escaping.
        body = f"""<!doctype html><html><head><title>Vuln Lab</title></head><body>
<h1>Vuln Lab - Reflected XSS</h1>
<form method="get" action="/search">
  <input name="q" placeholder="Search...">
  <button type="submit">Search</button>
</form>
<p>Results for: {q}</p>
</body></html>"""
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(body.encode())
    def log_message(self, *a):
        pass

if __name__ == '__main__':
    print('Vuln lab on http://127.0.0.1:8000/search?q=test')
    HTTPServer(('127.0.0.1', 8000), H).serve_forever()
