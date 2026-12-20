import sys,http.server,threading,functools,base64,json
from playwright.sync_api import sync_playwright
from PIL import Image
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/mdl'));threading.Thread(target=s.serve_forever,daemon=True).start()
def shots(M):
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page();g.on('pageerror',lambda e:print(e));g.route('**/three.js',lambda r:r.fulfill(path='/home/claude/ab/t/three-all.js'));g.goto(f'http://127.0.0.1:{s.server_port}/w.html')
        for n,(u,o) in enumerate(M):
            r=g.evaluate('a=>shot(...a)',[u,o]);f=f'/tmp/w{n}.jpg';open(f,'wb').write(base64.b64decode(r.split(',')[1]));out.append(f)
        b.close()
    return out
def sheet(F,out,c=6,w=400):
    h=w*680//520;i=Image.new('RGB',(c*w,-(-len(F)//c)*h))
    for n,f in enumerate(F): i.paste(Image.open(f).resize((w,h)),(n%c*w,n//c*h))
    i.save(out)
