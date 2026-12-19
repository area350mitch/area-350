from t1 import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':360,'height':640},has_touch=True,is_mobile=True);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1';window.H=[];addEventListener('click',e=>H.push(e.target.id),true)"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate("S.stop=true;window.N=0;{const h=horn;horn=(...a)=>{N++;return h(...a)}}")
    g.tap('#horn');g.wait_for_timeout(600);print(g.evaluate('[N,H]'));b.close()
