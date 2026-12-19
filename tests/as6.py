import sys
from t1c import *
OUT='/home/claude/mk/a/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=390,height=780),device_scale_factor=1.5);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.goto('http://127.0.0.1:8395/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate('S.stop=true');g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("setInterval=()=>0;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;S.foot=false;hudMode();toRoad(0,0,0);car.v=12")
    run=lambda n=4,d=.05:ev(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    tm=lambda z:ev(f"clockOf=()=>Date.parse('{z}');skyTick();for(let i=0;i<90;i++)blend(.1)")
    hide="white(0);$('ui').style.visibility='hidden';document.querySelectorAll('.sheet,#memory,#cine').forEach(e=>e.hidden=true)"
    def sh(n):ev(hide);g.screenshot(path=OUT+n+'.jpg',type='jpeg',quality=90);print(n,flush=True)
    def tr(s):
        try:ev(s)
        except Exception as e:print('ERR',str(e)[:120])

    OUT='/home/claude/mk/w/';import os;os.makedirs(OUT,exist_ok=True)
    def sh(n):
        ev(hide+";$('qw')&&0;document.querySelectorAll('.tag').forEach(e=>e.style.display='none')");g.screenshot(path=OUT+n+'.jpg',type='jpeg',quality=90);print(n,flush=True)
    g.set_viewport_size(dict(width=360,height=360));ev("loadPeople()");day='2026-08-18T19:00:00Z';nite='2026-08-19T04:00:00Z';tm(day)
    def car0(x=''):tr("S.foot=false;hudMode();toRoad(0,0,0);car.v=0;S.look=0;S.tilt=.28;S.cam=0;camNow=null;"+x);run(3)
    for k,y in [('horse',-1.5),('bike',-1.5),('snow',-1.4)]:
        car0();tr(f"startRide('{k}');HOOK.clr=()=>[guy.x,guy.z,16]");run(4);tr("guy.x+=Math.cos(RI.yaw)*10;guy.z+=Math.sin(RI.yaw)*10;inp.run=1");run(12);tr(f"S.look=RI.yaw{y};S.tilt=.1");run(2);sh(k);tr("inp.run=0;RI.v=0;endRide(true)")
    car0("HOOK.clr=null");tr("hitch('flat')");run(6);tr("S.look=.9");run(2);sh('haul');tr("TOW=null")
    car0();tr("world.maps.forEach(m=>m.rails=null);(()=>{const m=[...world.maps.values()][0],o=roadAhead(330);m.rails=[[[o.x-Math.sin(o.yaw)*500,o.z+Math.cos(o.yaw)*500],[o.x,o.z],[o.x+Math.sin(o.yaw)*500,o.z-Math.cos(o.yaw)*500]]]})();trainRace()");run(4);tr("(()=>{const q=railAt(TR2,TR2.s+TR2.dir*14);car.x=q[0]+Math.cos(q[3]+1.2)*16;car.z=q[2]+Math.sin(q[3]+1.2)*16;car.yaw=Math.atan2(q[2]-car.z,q[0]-car.x);car.y=world.ground(car.x,car.z);settle(1);camNow=null;HOOK.clr=()=>[car.x,car.z,40]})()");run(2);sh('train');tr("TR2=null;goal(null);HOOK.clr=null")
    car0();tr("S.foot=true;hudMode();beast('bigfoot');HOOK.clr=()=>[guy.x,guy.z,16];guy.x=car.x+12;guy.z=car.z+9;guy.y=world.land(guy.x,guy.z);bigfoot&&0;window.BFX=Object.keys(BF||{});herd.push({k:'elk',x:guy.x+5,z:guy.z,y:guy.y,yaw:2,v:0,t:99,st:0,s:0})");run(2);tr("S.look=.1;S.tilt=.1");run(1);sh('elk');tr("herd.length=0")
    car0();tr("ufoChase()");run(36);sh('ufo');tr("UF=null;goal(null)")
    car0();tr("WX.kind='storm';for(let i=0;i<90;i++)blend(.1);S.tilt=.02");run(20);sh('storm');tr("WX.kind='clear';for(let i=0;i<90;i++)blend(.1)")
    car0();tr("openGate?openGate('dino'):0");run(6);sh('gate');tr("GATE=null")
    tr("S.foot=true;hudMode();EK||=engKit();enterRealm(engineRoom())");run(8);tr("guy.x=-5.5;guy.z=3.2;S.look=.9;camNow=null");run(6);sh('engine');tr("leaveRealm(true)")
    tr("enterRealm(planetRoom('mars'))");run(8);tr("S.look=2.4;guy.x=-12;guy.z=20");run(6);sh('mars');tr("leaveRealm(true)")
    tr("enterRealm(baseRoom())");run(8);sh('base');tr("leaveRealm(true)")
    car0();tr("S.foot=true;hudMode();guy.x=car.x+9;guy.z=car.z+9;cropCircle()");run(2);tr("if(CC2){guy.x=CC2.x;guy.z=CC2.z;guy.y=CC2.y;S.tilt=.8}");run(24);sh('crop');tr("CC2=null;goal(null)")
    car0();tr("S.foot=true;hudMode();guy.x=car.x+6;guy.z=car.z+6;guy.y=world.land(guy.x,guy.z);const f=person(3,guy.x+2,guy.z+.4,3,{keep:true});f.talk=true;S.look=.5;S.tilt=.12");run(6);sh('jobs')
    tm(nite);car0();tr("HO.off=1;fireworks(40);S.tilt=-.12");run(140);sh('fire');tr("HO.on=0;HO.shells=[]")
    car0();tr("S.foot=true;hudMode();HOOK.clr=()=>[guy.x,guy.z,12];guy.x=car.x+12;guy.z=car.z+12;guy.y=world.land(guy.x,guy.z);START.ghost(1);guy.x=MQ.l[0].x-4;guy.z=MQ.l[0].z;S.look=0;S.tilt=.1");run(40);tr("guy.x=MQ.l[0].x-4;guy.z=MQ.l[0].z;S.look=0");run(2);sh('ghost');tr("MQ=null;goal(null);HOOK.clr=null")
    car0();tr("makeCamp()");run(30);sh('camp')
    tr("openShip0=0");car0();tr("S.foot=true;hudMode()");
    b.close()
