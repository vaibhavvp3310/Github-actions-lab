from http.server import HTTPServer, BaseHTTPRequestHandler
import json, re

RULES = [
    (r'\b(down|outage|crash)\b', 'P1'),
    (r'\b(slow|latency|timeout)\b', 'P2'),
    (r'\b(bug|error|fail)\b',       'P3'),
]

#test
class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(
            int(self.headers['Content-Length'])))
        text = body.get('description', '').lower()
        priority = 'P4'
        for pattern, level in RULES:
            if re.search(pattern, text):
                priority = level
                break
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(
            {'priority': priority}).encode())

if __name__ == '__main__':
    HTTPServer(('', 8080), Handler).serve_forever()