import sys,http.server,threading,functools,base64,json
from playwright.sync_api import sync_playwright
from PIL import Image
M=json.loads(sys.argv[1]);out=sys.argv[2]
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/mdl')
s=http.server.ThreadingHTTPServer(('127.0.0.1',8455),H);threading.Thread(target=s.serve_forever,daemon=True).start()
im=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page();g.route('**/three.js',lambda r:r.fulfill(path='/home/claude/ab/t/three-all.js'));g.goto('http://127.0.0.1:8455/v.html')
    for n,m in enumerate(M):
        try:
            r=g.evaluate("a=>shot(...a)",m);open(f'/tmp/m{n}.png','wb').write(base64.b64decode(r['img'].split(',')[1]));im.append(f'/tmp/m{n}.png');print(n,m[0].split('/')[-1],int(r['tri']),r['an'][:24],[round(x,2) for x in r['size']])
        except Exception as e: print(n,m,str(e)[:200])
    b.close()
i=Image.new('RGB',(min(6,len(im))*400,((len(im)+5)//6)*520))
for n,f in enumerate(im): i.paste(Image.open(f).convert('RGB'),(n%6*400,n//6*520))
i.save(out)
