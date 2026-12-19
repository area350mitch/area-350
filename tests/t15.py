from t1 import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True,timezone_id='America/Denver');c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready&&RB',timeout=110000);g.evaluate("S.stop=true");g.evaluate(SETTLE)
    T="clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';for(let i=0;i<90;i++)blend(.1);herd.length=0;animals=()=>{};$('toast').hidden=true;"
    g.evaluate(T+"car.v=14;tick(.016,1);hudMode()");g.screenshot(path='c0.png');g.evaluate("car.v=0;$('menu').hidden=false;labels();doorLabel()");g.screenshot(path='c1.png')
    g.tap('#backb');g.wait_for_timeout(300);print('inside',g.evaluate('S.inside'));g.evaluate("for(let i=0;i<12;i++){RB.at=performance.now()-60;robotPose(performance.now())}tick(.016,2)");g.screenshot(path='c2.png')
    g.evaluate("goOutside();S.look=guy.yaw+Math.PI-.5;S.tilt=.1;camNow=null;for(let i=0;i<12;i++){RB.at=performance.now()-60;robotPose(performance.now())}tick(.016,2)");g.screenshot(path='c3.png')
    g.evaluate("$('menu').hidden=false");g.tap('#lookb');g.wait_for_timeout(300);g.screenshot(path='c4.png');g.set_viewport_size({'width':780,'height':360});g.evaluate("$('sheet').hidden=true;S.foot=false;hudMode();S.look=0;camNow=null;tick(.016,3)");g.screenshot(path='c5.png');b.close()
