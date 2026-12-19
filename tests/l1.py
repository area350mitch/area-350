import t1,sys
t1.s.shutdown()
import http.server,threading,functools
s=http.server.ThreadingHTTPServer(('127.0.0.1',8398),functools.partial(t1.Q,directory=sys.argv[1]));threading.Thread(target=s.serve_forever,daemon=True).start()
from playwright.sync_api import sync_playwright
import json
V=json.loads(sys.argv[2]);out=sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':390,'height':780},device_scale_factor=1.5);c.route(lambda u:'127.0.0.1' not in u,t1.fake.handle)
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:600]));g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'ERR_FAILED' not in m.text else None)
    g.goto('http://127.0.0.1:8398/index.html');g.wait_for_function('S.ready&&TK',timeout=90000);g.evaluate('S.stop=true');g.evaluate(t1.SETTLE);g.evaluate("level(0);S.gx=0;$('sheet').hidden=true;animals=()=>{};WX.kind='clear'")
    for name,hour,look,js in V:
        g.evaluate("([h,l,js])=>{clockOf=()=>Date.parse('2026-12-18T'+h+':00Z');skyTick();if(typeof look2!=='undefined')look2=l;eval(js||'');$('toast').hidden=true;for(let i=0;i<90;i++)blend(.1);camNow=null;for(let i=0;i<3;i++)tick(.016,50+i*.016);$('toast').hidden=true}",[hour,look,js]);g.screenshot(path=f'{out}/{name}.png')
    print('gl',g.evaluate('gl.getError()'));b.close()
