import sys
from t1 import *
OUT='/home/claude/mk/a/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=390,height=780),device_scale_factor=2);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate('S.stop=true');g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("setInterval=()=>0;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;S.foot=false;hudMode();toRoad(0,0,0);car.v=12")
    run=lambda n=4,d=.05:ev(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    tm=lambda z:ev(f"clockOf=()=>Date.parse('{z}');skyTick();for(let i=0;i<90;i++)blend(.1)")
    hide="white(0);$('ui').style.visibility='hidden';document.querySelectorAll('.sheet,#memory,#cine').forEach(e=>e.hidden=true)"
    def sh(n):ev(hide);g.screenshot(path=OUT+n+'.jpg',type='jpeg',quality=90);print(n,flush=True)
    def tr(s):
        try:ev(s)
        except Exception as e:print('ERR',str(e)[:120])
    tm('2026-08-18T19:00:00Z');run(6);sh('day');open(OUT+'mini.txt','w').write(ev("document.querySelector('#mini canvas').toDataURL()"))
    ev("S.cam=2");run(3);sh('cab');ev("S.cam=0")
    tm('2026-08-19T01:50:00Z');run(4);sh('dusk');tm('2026-08-19T04:00:00Z');run(4);sh('night')
    ev("S.look=2.5");run(2);sh('front');ev("S.look=0")
    tm('2026-08-18T19:00:00Z');ev("S.foot=true;hudMode();guy.x=car.x+4;guy.z=car.z+5;guy.y=car.y;S.look=car.yaw+.5;guy.yaw=S.look");run(6);sh('foot')
    g.set_viewport_size(dict(width=360,height=240))
    tr("S.foot=false;hudMode();toRoad(0,0,0);HOOK.clr=()=>[car.x,car.z,40];startRide('horse')");run(6);tr("S.look=RI.yaw-1.2");run(2);sh('q_horse');tr("endRide(true);startRide('balloon');inp.run=1");run(120);sh('q_balloon');tr("inp.run=0;endRide(true);HOOK.clr=null")
    tr("S.foot=true;hudMode();enterRealm(planetRoom('moon'))");run(6);sh('q_moon');tr("leaveRealm(true);enterRealm(caveRoom())");run(6);sh('q_cave');tr("leaveRealm(true)")
    tr("S.foot=false;hudMode();toRoad(0,0,0);car.v=0;cowRun();S.cam=0");run(30);sh('q_ufo');tr("COWS=null;if(S.fly)flyMode()");run(60)
    tr("toRoad(0,0,0);car.v=15;copT=0;COP={x:car.x-Math.cos(car.yaw)*11,z:car.z-Math.sin(car.yaw)*11,y:car.y,yaw:car.yaw,v:15,tr:[],k:0,t:0,far:0,lim:11,sp:60}");tr("S.look=Math.PI+.45");run(2);sh('q_cop');tr("COP=null;S.look=0")
    tm('2026-08-19T04:00:00Z');tr("toRoad(0,0,0);car.v=0;AU2.force=60;AU2.said=1;S.look=-1.57-car.yaw;S.tilt=-.1");run(110);sh('q_aurora');tr("AU2.force=0;AU2.k=0;FX.night=0;S.tilt=.28;S.look=0")
    b.close()
