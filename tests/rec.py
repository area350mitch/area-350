import sys
from t1 import *
OUT='/home/claude/mk/a/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=390,height=780),device_scale_factor=1.5);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate('S.stop=true');g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("setInterval=()=>0;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;S.foot=false;hudMode();toRoad(0,0,0);car.v=12")
    run=lambda n=4,d=.05:ev(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    tm=lambda z:ev(f"clockOf=()=>Date.parse('{z}');skyTick();for(let i=0;i<90;i++)blend(.1)")
    hide="white(0);$('ui').style.visibility='hidden';document.querySelectorAll('.sheet,#memory,#cine').forEach(e=>e.hidden=true)"
    def sh(n):ev(hide);g.screenshot(path=OUT+n+'.jpg',type='jpeg',quality=90);print(n,flush=True)
    def tr(s):
        try:ev(s)
        except Exception as e:print('ERR',str(e)[:120])
    ev(hide)
    for k,z in [('dusk','2026-08-19T01:50:00Z'),('night','2026-08-19T04:00:00Z'),('day','2026-08-18T19:00:00Z')]:
        ev("toRoad(0,0,0);HOOK.clr=null");tm(z);ev("window.O_=onRoad(car.x,car.z,car.yaw);O_.v=15;car.v=15;camNow=null;window.T_=performance.now()/1000");run(10)
        os.makedirs(f'/home/claude/mk/f/{k}',exist_ok=True);M=[]
        for i in range(120):
            ev("(()=>{O_.fresh=true;O_.v=15;roll(O_,.05);car.x=O_.x;car.z=O_.z;car.v=15;car.yaw+=wrapA(O_.yaw-car.yaw)*.18;T_+=.05;tick(.05,T_);$('ui').style.visibility='hidden';$('toast').hidden=true})()")
            g.screenshot(path=f'/home/claude/mk/f/{k}/{i:03}.jpg',type='jpeg',quality=88)
            if i%3==0:M.append(ev("document.querySelector('#mini canvas').toDataURL('image/png')"))
        json.dump(M,open(f'/home/claude/mk/f/{k}.json','w'));print(k,flush=True)
    b.close()
