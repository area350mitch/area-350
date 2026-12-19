from t1 import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':780,'height':560});c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate("S.stop=true");g.evaluate(SETTLE)
    g.add_style_tag(content='#ui,.sheet{display:none!important}')
    for t in ('day','sunset','night'):
        g.evaluate("t=>{S.gx=0;animals=()=>{};herd.length=0;S.cam=0;S.time=t;S.tilt=-.02;S.look=Math.PI-.75;camNow=null;for(let i=0;i<80;i++)blend(.1);const c0=window.c0||(window.c0=camera);for(let i=0;i<3;i++)render(1,.016)}",t);g.screenshot(path=f'/home/claude/dz/img/truck-{t}.png')
    g.set_viewport_size({'width':780,'height':1688})
    for t in ('day','sunset','night'):
        g.evaluate("t=>{S.time=t;S.tilt=.28;S.look=.3;camNow=null;for(let i=0;i<80;i++)blend(.1);for(let i=0;i<3;i++)render(1,.016)}",t);g.screenshot(path=f'/home/claude/dz/img/drive-{t}.png')
    b.close()
