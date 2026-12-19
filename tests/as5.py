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
    import os
    tm('2026-08-19T04:00:00Z');ev("toRoad(0,0,0);window.O_=onRoad(car.x,car.z,car.yaw);O_.v=20;car.v=20;S.look=2.75;S.tilt=.2;camNow=null;window.T_=performance.now()/1000;window.H_=[]");run(4);ev(hide)
    os.makedirs('/home/claude/mk/f/cop',exist_ok=True)
    for i in range(78):
        ev("(()=>{O_.fresh=true;O_.v=20;roll(O_,.05);car.x=O_.x;car.z=O_.z;car.v=20;car.yaw+=wrapA(O_.yaw-car.yaw)*.18;H_.push([car.x,car.z,car.yaw,car.y]);const q=H_[Math.max(0,H_.length-14)];const l=-1.2;COP={x:q[0]-Math.cos(q[2])*3,z:q[1]-Math.sin(q[2])*3,y:q[3],yaw:q[2],v:20,tr:[],k:0,t:T_%1e3,far:0,lim:11,sp:47};T_+=.05;tick(.05,T_);$('ui').style.visibility='hidden';$('toast').hidden=true;document.querySelectorAll('.sheet').forEach(e=>e.hidden=true)})()")
        if i>=14:g.screenshot(path=f'/home/claude/mk/f/cop/{i-14:03}.jpg',type='jpeg',quality=88)
    print('cop',flush=True);ev("COP=null;S.look=0;S.tilt=.28")
    g.set_viewport_size(dict(width=360,height=240));tm('2026-08-18T19:00:00Z')
    tr("toRoad(0,0,0);car.v=0;S.foot=true;hudMode();guy.x=car.x+9;guy.z=car.z+9;guy.y=world.land(guy.x,guy.z);HOOK.clr=()=>[guy.x,guy.z,30];jetpack();inp.jet=1");run(34);sh('q_jet');tr("inp.jet=0");run(70);tr("jetpack();HOOK.clr=null")
    tr("enter0=enter;enter=async()=>{};skiAt(['Test Hill',39.63,-105.32])");g.wait_for_timeout(500);run(60);sh('q_ski');tr("endRide(true);enter=enter0;SKI.l=[]")
    tr("S.foot=false;hudMode();toRoad(0,0,0);car.v=0;HOOK.clr=()=>[car.x,car.z,60];driveIn('abduct')");run(170);tr("S.look=DIN.b;S.tilt=.1");run(3);sh('q_movie');tr("DIN=null;FX.night=0;S.look=0;S.tilt=.28")
    tr("toRoad(0,0,0);HOOK.clr=()=>[car.x,car.z,40];car.v=8;hitch('boat')");run(16);tr("S.look=.8");run(2);sh('q_tow');tr("TOW=null;S.look=0")
    tr("S.foot=true;hudMode();POOL={x:car.x+9,z:car.z+9,y:world.land(car.x+9,car.z+9),n:'T'};guy.x=POOL.x+2;guy.z=POOL.z;HOOK.clr=()=>[POOL.x,POOL.z,30]");run(4);tr("action()[1]()");run(50);sh('q_pool')
    b.close()
