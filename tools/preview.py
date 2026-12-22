"""Local preview server with byte ranges (Safari needs them for video) and no caching."""
import http.server, os, re, sys
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self): self.send_header("Cache-Control","no-store"); self.send_header("Accept-Ranges","bytes"); super().end_headers()
    def log_message(self,*a): pass
    def do_GET(self):
        m=re.fullmatch(r"bytes=(\d+)-(\d*)", self.headers.get("Range","")); p=self.translate_path(self.path)
        if not m or not os.path.isfile(p): return super().do_GET()
        n=os.path.getsize(p); a=int(m[1]); b=min(int(m[2]) if m[2] else n-1, n-1)
        if a>=n: self.send_response(416); self.send_header("Content-Range",f"bytes */{n}"); self.end_headers(); return
        self.send_response(206); self.send_header("Content-Type",self.guess_type(p)); self.send_header("Content-Range",f"bytes {a}-{b}/{n}"); self.send_header("Content-Length",str(b-a+1)); self.end_headers()
        with open(p,"rb") as f:
            f.seek(a); left=b-a+1
            while left>0:
                c=f.read(min(65536,left))
                if not c: break
                try: self.wfile.write(c)
                except OSError: return
                left-=len(c)
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
http.server.ThreadingHTTPServer(("127.0.0.1",int(sys.argv[1]) if len(sys.argv)>1 else 4321),H).serve_forever()
