#!/usr/bin/env python3
"""Dev server for Charge & Camp with no-cache headers (prevents stale JS during iteration)."""
import http.server, socketserver, functools

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, must-revalidate')
        self.send_header('Expires', '0')
        super().end_headers()

class NoCacheTCPServer(http.server.ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True

PORT = 8777
with NoCacheTCPServer(("127.0.0.1", PORT), NoCacheHandler) as httpd:
    print(f"serving on http://127.0.0.1:{PORT} (no-cache)")
    httpd.serve_forever()