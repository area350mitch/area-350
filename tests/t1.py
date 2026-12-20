import os,sys,http.server,threading,functools,json,time;sys.path.insert(0,'/home/claude/cotest');import fake
from playwright.sync_api import sync_playwright
PORT=int(os.environ.get('PORT',8399))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),functools.partial(Q,directory=os.environ.get('CO','/home/claude/co3')));threading.Thread(target=s.serve_forever,daemon=True).start()
def page(p,w=900,h=620,spot=(-105.3187,39.6331,0)):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':w,'height':h});c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=spot[0],lat=spot[1],yaw=spot[2])));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error','warning') else 0)
    g.goto('http://127.0.0.1:%d/index.html'%PORT);t=time.time()
    try:g.wait_for_function('S.ready',timeout=110000)
    except Exception as e:print('NOT READY',g.evaluate("JSON.stringify([net.got,net.fails,net.busy,net.wait.length,[...world.tiles.values()].filter(t=>t.z==16).map(t=>[t.d|0,!!t.mesh,!!t.im,!!t.map.ready,t.map.bad])])")[:1500],fake.log);raise
    print('ready in',round(time.time()-t,1));g.evaluate("S.stop=true;J.askedSpark=1;$('sheet').hidden=true");return b,g
SETTLE="async(n=1)=>{const T=performance.now();while(performance.now()-T<45000){const l=world.stream(cx(),cz(),300);await new Promise(r=>setTimeout(r,15));if(!l&&!world.todo.length)break}for(let i=0;i<4;i++)tick(.016,1);return JSON.stringify({show:world.show.length,left:world.todo.length,near:world.show.filter(t=>t.z==16).length,trees:world.show.reduce((a,t)=>a+(t.nTrees||0),0),houses:[...world.maps.values()].map(m=>m.nHouses),lines:[...world.maps.values()].reduce((a,m)=>a+m.lines.length,0),car:[car.x,car.y,car.z].map(Math.round),err:gl.getError(),road:world.streetName(car.x,car.z),town})}"
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=page(p);print(g.evaluate(SETTLE));g.screenshot(path='/home/claude/cotest/a1.png')
        g.evaluate("door()");g.evaluate("()=>{for(let i=0;i<80;i++){inp.y=-1;walk(1/60)}inp.y=0;S.look+=.5;camNow=null;for(let i=0;i<3;i++)tick(.016,1)}");g.screenshot(path='/home/claude/cotest/a2.png');print(fake.log);b.close()
