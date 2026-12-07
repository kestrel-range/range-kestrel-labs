#!/usr/bin/env python3
"""Mock SOC API for SLT-06 (fictional). Author: Paul Gault. Run: python3 mock_api.py  (port 8089)."""
import hashlib, json
from http.server import BaseHTTPRequestHandler, HTTPServer
seen = set()
def rep(ip): h = int(hashlib.sha256(ip.encode()).hexdigest()[:4], 16); return ['malicious', 'suspicious', 'clean'][h % 3], ['RO', 'US', 'CN', 'BR'][h % 4]
def flaky(ip): return int(hashlib.sha256(('f' + ip).encode()).hexdigest()[:2], 16) % 4 == 0
class H(BaseHTTPRequestHandler):
    def _j(self, code, o): b = json.dumps(o).encode(); self.send_response(code); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path.startswith('/v1/ip/'):
            ip = self.path.split('/')[-1]
            if flaky(ip) and ip not in seen: seen.add(ip); print('503', ip, flush=True); return self._j(503, {'error': 'temporarily unavailable'})
            r, c = rep(ip); print('200', ip, flush=True); return self._j(200, {'ip': ip, 'reputation': r, 'country': c})
        self._j(404, {})
    def do_POST(self):
        n = int(self.headers.get('Content-Length') or 0); body = json.loads(self.rfile.read(n) or b'{}')
        if self.path.endswith('/disable') and not body.get('approval_id'): return self._j(403, {'error': 'approval id required'})
        self._j(200, {'ok': True}); print('POST', self.path, flush=True)
    def log_message(self, *a): pass
HTTPServer(('127.0.0.1', 8089), H).serve_forever()
