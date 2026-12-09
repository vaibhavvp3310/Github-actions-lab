import importlib, json, io, types
from http.server import BaseHTTPRequestHandler

def _make_request(description): 
  app = importlib.import_module('app') 
  env = {'REQUEST_METHOD': 'POST', 
         'CONTENT_TYPE': 'application/json'} 
  body = json.dumps({'description': description}).encode() 
  handler = type('T', (app.Handler,),
                 {'rfile': io.BytesIO(body), 
                  'wfile': io.BytesIO(), 
                  'requestline': 'POST / HTTP/1.1', 
                  'client_address': ('127.0.0.1', 0), 
                  'server': types.SimpleNamespace(server_address=('', 8080)), 
                  'headers': {'Content-Length': str(len(body))}, 
                  'log_message': lambda *a, **k: None})
  handler.do_POST(handler) 
  handler.wfile.seek(0) 
  return json.loads(handler.wfile.read())

def test_outage(): assert _make_request('site is down')['priority'] == 'P1'
def test_slow(): assert _make_request('page is slow')['priority'] == 'P2'
def test_bug(): assert _make_request('login error')['priority'] == 'P3'
def test_normal(): assert _make_request('add button')['priority'] == 'P4'
def test_empty(): assert _make_request('')['priority'] == 'P4'
