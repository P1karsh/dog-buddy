"""Dev-only static server for the playground and sprite preview.

Same as `python -m http.server`, but tells the browser never to cache, so edits
show up on the next reload.  Usage: python tools/dev_server.py [port]
"""
import http.server
import sys


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5178
    http.server.ThreadingHTTPServer(('127.0.0.1', port), NoCacheHandler).serve_forever()
