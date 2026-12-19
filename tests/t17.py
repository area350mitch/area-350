from t1 import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':390,'height':780},timezone_id='America/Denver');c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready&&SU',timeout=80000);g.evaluate("S.stop=true");g.evaluate(SETTLE)
    print(g.evaluate("[look,Object.keys(LOOKS)]"))
    print(g.evaluate("()=>{const o=[];for(const k of [...Object.keys(LOOKS),'nothing']){look=k;try{hands();dress(k);for(let i=0;i<4;i++){$('viewb').click();render(1,.016)}o.push(k+' ok')}catch(e){o.push(k+' '+e.message)}}look='suit';return o}"))
    print(g.evaluate("()=>{for(let i=0;i<5;i++){camNow=null;render(1,.016);const v=viewName();if(/wheel|driver|first|eyes|seat/i.test(v))return v;$('viewb').click()}return viewName()}"));g.evaluate("camNow=null;render(1,.016)");g.screenshot(path='f0.png')
    r=g.evaluate("()=>{S.foot||door();guy.v=2;const t=performance.now();for(let i=0;i<60;i++){SU.at=i+1;suitPose(i*16+50)}return (performance.now()-t)/60}");print('ms per pose',r)
    g.evaluate("()=>{S.eyes=false;guy.v=0;goIn&&goIn()}") if g.evaluate("typeof goIn==='function'") else g.evaluate("$('backb').click()")
    g.wait_for_timeout(1500);g.evaluate("S.eyes=false;camNow=null;render(1,.016)");print('inside',g.evaluate("S.inside"));g.screenshot(path='f1.png');b.close()
