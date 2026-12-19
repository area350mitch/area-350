from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");g.evaluate("setInterval=()=>0;$('sheet').hidden=true;clockOf=()=>Date.parse('2026-08-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{};GD=null;J.tours={asked:1,engine:1,time:1};mibT=1e9;slideT=1e9;copW=1e9;realWeather=()=>{};ckT=1e9;J.suits=Object.keys(BONUS)")
    ev=g.evaluate
    run=lambda n=4,d=.05:ev(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    def sh(n):
        ev("if(!CUT)white(0);$('toast').hidden=true;$('sheet').hidden=true");g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    for k in ['horse','bike','snow']:
        ev("toRoad(0,0,0);car.v=0");ev(f"startRide('{k}');HOOK.clr=()=>[guy.x,guy.z,14]");run(5);ev("guy.x+=Math.cos(RI.yaw)*9;guy.z+=Math.sin(RI.yaw)*9;inp.run=1");run(12);ev("S.look=RI.yaw-1.7;S.tilt=.1");run(2);sh('H_'+k);ev("inp.run=0;RI.v=0;endRide(true)");run(2)
    ev("S.foot=false;hudMode();toRoad(0,0,0);car.v=0;HOOK.clr=()=>[car.x,car.z,60];WX.kind='clear';driveIn('abduct')");run(170);ev("S.look=DIN.b;S.tilt=.1");run(3);sh('H_movie');print(ev("[DIN.b,DIN.y-car.y]"));ev("DIN=null;FX.night=0")
    ev("clockOf=()=>Date.parse('2026-12-19T05:00:00Z');skyTick();for(let i=0;i<90;i++)blend(.1);AU2.force=60;S.foot=true;hudMode();guy.x=car.x+4;guy.z=car.z+4;guy.y=car.y;S.look=-1.57;S.tilt=-.15;HO.off=1;camNow=null");run(120);sh('H_aurora')
    ev("AU2.force=0;AU2.k=0;S.tilt=-.3;fireworks(30)");run(160);sh('H_fire');ev("HO.on=0;HO.shells=[];HO.off=0;HO.t=0;AU2.k=0;S.tilt=.1;S.foot=false;hudMode();S.cam=0;S.look=-.5");run(70);sh('H_xmas');print(ev("HO.l.length"))
    ev("HOOK.clr=null;skyTick();enterRealm(planetRoom('moon'))");run(6);ev("S.look=-.6;guy.x=20");run(3);sh('H_moon');ev("leaveRealm(true)")
    ev("world.maps.forEach(m=>m.rails=null);S.foot=false;hudMode();toRoad(0,0,0);car.v=0;(()=>{const m=[...world.maps.values()][0],o=roadAhead(330);window.oo=o&&[o.x,o.z,o.yaw];if(o)m.rails=[[[o.x-Math.sin(o.yaw)*500,o.z+Math.cos(o.yaw)*500],[o.x,o.z],[o.x+Math.sin(o.yaw)*500,o.z-Math.cos(o.yaw)*500]]]})();WX.kind='clear';clockOf=()=>Date.parse('2026-08-18T19:00:00Z');skyTick();for(let i=0;i<90;i++)blend(.1);$('sheet').hidden=true;trainRace()");print(ev("[oo,!!TR2]"),g.inner_text('#sheetT'))
    if ev("!!TR2"):
        run(20);ev("(()=>{const q=railAt(TR2,TR2.s);car.x=q[0]-12;car.z=q[2]-12;car.y=world.ground(car.x,car.z);S.look=.78-car.yaw;HOOK.clr=()=>[car.x,car.z,50]})()");run(2);sh('H_train')
    ev("TR2=null;goal(null);HOOK.clr=()=>[car.x,car.z,50];toRoad(0,0,0);car.v=0;S.look=0;J.mud=1;hitch('boat')");run(4);ev("S.look=1.5;S.cam=0");run(3);sh('H_boat')
    ev("TOW=null;herd.length=0;const k=beast('cow');herd.push({k:'cow',x:car.x+9,z:car.z+5,y:car.y,yaw:1,v:0,t:99,st:0,s:0});S.look=.5");run(1);sh('H_cow')
    print('gl',ev('gl.getError()'));b.close()
