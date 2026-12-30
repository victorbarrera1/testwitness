from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import json, argparse
from lab import evaluate
ROOT=Path(__file__).parent
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path=='/api/results':
   data=json.dumps(evaluate()).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data);return
  p=ROOT/'index.html';data=p.read_bytes();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def log_message(self,*a): pass
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--port', type=int, default=3000)
 args=parser.parse_args()
 ThreadingHTTPServer(('127.0.0.1',args.port),H).serve_forever()
