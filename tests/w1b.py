from t1 import *
import sys
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
only=sys.argv[1:];W=lambda k:not only or k in only
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK");g.evaluate("setInterval=()=>0;$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{};GD=null;J.tours={asked:1,engine:1,time:1};mibT=1e9;Object.assign(J.stamps,{})")
    run=lambda n=4,d=.05:g.evaluate(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    def sh(n,k=1):
        g.evaluate("if(!CUT)white(0)")
        if k:g.evaluate("$('toast').hidden=true")
        g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    if W('menu'):
        g.evaluate("adv()");sh('w0');g.evaluate("adv('chase')");g.evaluate("$('sheet').hidden=true")
    if W('base'):
        g.evaluate("J.ship=[0,1,2,3,4];ST.dino='x';ST.gold='x';J.fish={rainbow:14};J.beasts.stego={};goBase()");run(40);sh('w1');run(80);ck('in base',g.evaluate("!!R_&&R_.base"));run(4);sh('w2');g.evaluate("guy.x=-13;guy.z=8;S.look=1.2;guy.yaw=1.2");run(4);sh('w3');print(g.evaluate("tag3.innerHTML.slice(0,500)+R_.at"));print(g.inner_text('#door'));g.evaluate("guy.x=12;guy.z=6;S.look=.6");run(4);sh('w4');g.evaluate("J.ship=[0,1,2,3,4,5,6,7];leaveRealm(true);enterRealm(baseRoom())");g.evaluate("guy.x=-2;guy.z=4;S.look=-.3;guy.yaw=-.3");run(4);sh('w5');g.evaluate("leaveRealm(true)");run(3);ck('left',g.evaluate("!R_"))
    if W('foot'):
        g.evaluate("BF=null;S.foot=true;hudMode();guy.x=car.x+6;guy.z=car.z+6;miles0=miles;BF={P:bfTrail(),st:'trail',n:0,t:0};S.look=Math.atan2(BF.P[6].z-guy.z,BF.P[6].x-guy.x);S.tilt=.3");run(6);sh('x0')
        for i in range(3):
            g.evaluate("(()=>{const q=BF.P.at(-3);guy.x=q.x;guy.z=q.z;guy.y=world.land(q.x,q.z)})()");run(3);st=g.evaluate("BF&&BF.st");ck(f'seen {i}',st=='seen',st)
            g.evaluate("S.look=Math.atan2(BF.an.z-guy.z,BF.an.x-guy.x);S.tilt=.12;camNow=null");run(6 if i<2 else 40);g.evaluate("S.look=Math.atan2(BF.an.z-guy.z,BF.an.x-guy.x);camNow=null");run(2)
            if i!=1:sh('x3')
            g.evaluate("photo()");g.wait_for_timeout(1500);print(g.inner_text('#shotT'));sh(f'x{i+1}' if i<2 else 'x4');g.evaluate("$('shotX').click()");run(4)
        ck('bigfoot done',g.evaluate("J.bfoot")==3)
        g.evaluate("album()");g.wait_for_timeout(900);sh('x5');print(g.inner_text('#albumN'));g.evaluate("alb.hidden=true;S.foot=false;hudMode()")
    if W('brakes'):
        g.evaluate("toRoad(0,0,0);car.v=20;BR.h=.96;window.rp=makeRamp()");ck('ramp',g.evaluate("!!rp"));
        if g.evaluate("!!rp"):
            g.evaluate("const c=Math.cos(rp.yaw),s=Math.sin(rp.yaw);car.x=rp.x-c*30;car.z=rp.z-s*30;car.yaw=rp.yaw;car.y=world.ground(car.x,car.z);car.v=20;camNow=null;settle(1);settle(1)");run(4);g.evaluate("BR.h=.96;car.v=20");run(2);sh('y0')
            g.evaluate("car.x=rp.x+Math.cos(rp.yaw)*5;car.z=rp.z+Math.sin(rp.yaw)*5;car.y=world.ground(car.x,car.z);camNow=null;car.v=20");run(20);sh('y1');run(80);ck('stopped',g.evaluate("J.ramps")==1,g.evaluate("[car.v,BR.ramp&&1]"))
        g.evaluate("BR.ramp=BR.old=null;car.v=20;BR.low=true");run(60);print('low gear',g.evaluate("car.v"));g.evaluate("BR.low=false;car.v=0;BR.h=0")
    if W('mib'):
        g.evaluate("toRoad(0,0,0);car.v=0;callMib()");run(60);print(g.evaluate("MIB&&[MIB.st,Math.hypot(MIB.x-car.x,MIB.z-car.z)]"));g.wait_for_timeout(2500);run(80);g.evaluate("S.look=2.6;S.cam=0");run(40);g.evaluate("BF=null;S.foot=true;hudMode();guy.x=car.x;guy.z=car.z+3;guy.y=car.y;S.look=Math.atan2(MIB.z-guy.z,MIB.x-guy.x);$('sheet').hidden=true");g.wait_for_timeout(1800);g.evaluate("$('sheet').hidden=true");run(5);sh('y2');g.evaluate("S.foot=false;hudMode();MIB&&mibTalk()");print(g.inner_text('#sheetT'));sh('y3');g.evaluate("$('sheetB').children[2].click()");run(3);ck('mib over',g.evaluate("!MIB"))
    if W('storm'):
        g.evaluate("""const f0=fetch;window.fetch=(u,o)=>String(u).includes('latitude=37.10')?Promise.resolve(new Response(JSON.stringify(Array.from({length:63},(_,i)=>({current:{weather_code:i%9==4?73:i==20?95:i%7==0?61:0,wind_gusts_10m:10+i%30,temperature_2m:30}}))))):String(u).includes('weather.gov')?Promise.resolve(new Response(JSON.stringify({features:[{properties:{event:'Winter Storm Warning'}}]}))):f0(u,o)""");g.evaluate("storms()");g.wait_for_timeout(800);sh('y4');g.evaluate("$('sheet').hidden=true;openMap();A.z=6.4;paint()");g.wait_for_timeout(700);g.evaluate("paint()");sh('y5');g.evaluate("shut()");g.evaluate("CHASE={s:STM.hit[0],p:.9,t:0};WX.kind='snow';realWeather=()=>{}");
        for i in range(8):g.evaluate("car.v=12");run(20)
        ck('storm',g.evaluate("J.storms")==1,g.evaluate("[CHASE,WX.kind,car.v]"));g.evaluate("$('memory').hidden=true;WX.kind='clear'")
    if W('haul'):
        g.evaluate("""get0=get;get=(u,...a)=>u.includes('continue_straight')?Promise.resolve({routes:[{geometry:{coordinates:Array.from({length:60},(_,i)=>[-105.36+i*.0018,39.63+.004*Math.sin(i/6)])}}]}):get0(u,...a);window.PH=['Test Pass',39.633,-105.3187,7100,[39.63,-105.36],[39.63,-105.27],'the far side'];window.HR=0;startRun(PH).then(()=>HR=1)""");
        for i in range(60):
            g.wait_for_timeout(1500)
            if g.evaluate("HR"):break
        print(g.inner_text('#sheetT'),'|',g.inner_text('#sheetN'));g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true");run(4);sh('z0');g.evaluate("RUN.calm=-1;RUN.g=20;RUN.t=200;car.v=14");run(8);sh('z1');ck('one fell',g.evaluate("RUN.left")==5);g.evaluate("(()=>{const q=world.xz(S.goal.lon,S.goal.lat);car.x=q[0];car.z=q[1];car.v=0})()");run(3);print(g.inner_text('#sheetT'),'|',g.inner_text('#sheetN'));ck('paid',g.evaluate("!RUN&&Object.keys(J.hauls).length==1"))
        g.evaluate("$('sheet').hidden=true")
    print('gl',g.evaluate('gl.getError()'));b.close()
