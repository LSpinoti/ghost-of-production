#!/usr/bin/env python3
"""The graveyard page. serve.py [PORT]. Reads what the sexton wrote; it can't change anything."""
import http.server,json,os,sys,time
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.expanduser(os.environ.get("GHOST_DATA","~/ghost/graveyard"))
class S(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=H,**k)
    def log_message(s,*a): pass
    def j(s,b,t="application/json"):
        s.send_response(200); s.send_header("Content-Type",t); s.send_header("Cache-Control","no-store"); s.send_header("Content-Length",str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_GET(s):
        p=s.path.split("?")[0]
        if p in ("/stones.json","/events.jsonl"):
            try: b=open(G+p,"rb").read()
            except OSError: b=b"[]" if p.endswith(".json") else b""
            return s.j(b,"application/json" if p.endswith(".json") else "text/plain")
        if p=="/live":
            s.send_response(200); s.send_header("Content-Type","text/event-stream"); s.send_header("Cache-Control","no-store"); s.end_headers()
            f=None; quiet=0
            try:
                while True:
                    if not f and os.path.exists(G+"/events.jsonl"): f=open(G+"/events.jsonl"); f.seek(0,2)
                    l=f.readline() if f else ""
                    if l: s.wfile.write(f"data: {l.strip()}\n\n".encode()); s.wfile.flush(); quiet=0
                    else:
                        time.sleep(0.15); quiet+=1
                        if quiet%80==0: s.wfile.write(b": still here\n\n"); s.wfile.flush()
            except (BrokenPipeError,ConnectionResetError): return
        super().do_GET()
if __name__=="__main__":
    p=int(sys.argv[1]) if len(sys.argv)>1 else 8877; print(f"http://127.0.0.1:{p}"); http.server.ThreadingHTTPServer(("127.0.0.1",p),S).serve_forever()
