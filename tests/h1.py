from t1d import *
import sys
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x,flush=True)
only=sys.argv[1:];W=lambda k:not only or k in only
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate;ev("setInterval0=0;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.suits=Object.keys(BONUS);J.hats=Object.keys(HATS);WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;dirT=1e9")
    run=lambda n=4,d=.05:ev(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    def sh(n):ev("$('toast').hidden=true");g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    tm=lambda z:ev(f"clockOf=()=>Date.parse('{z}');skyTick();for(let i=0;i<90;i++)blend(.1)")
    tm('2026-08-19T01:50:00Z');ev("S.foot=false;hudMode();toRoad(0,0,0);car.v=12;mini()");run(6)
    if W('hud'):
        sh('V_drive')
        g.mouse.move(340,690);g.mouse.down();run(6);ck('gas press',ev("!!inp.gas"));sh('V_gas');g.mouse.up();ck('gas up',not ev("!!inp.gas"))
        g.mouse.move(102,590);g.mouse.down();g.mouse.move(150,610);g.mouse.move(180,660);run(2);print('steer',ev("[wheelA,inp.x]"));sh('V_steer');g.mouse.up();run(10)
        g.mouse.click(338,540);g.wait_for_timeout(350);ck('wheel open',ev("!!QW"));sh('V_wheel')
        q=ev("[QW.x,QW.y,QW.R]");g.mouse.click(q[0],q[1]);g.wait_for_timeout(200);ck('page 2',ev("qwp")==1);sh('V_wheel2');g.mouse.click(q[0],q[1]);g.wait_for_timeout(200);sh('V_wheel3');g.mouse.click(q[0],q[1]);g.wait_for_timeout(200);sh('V_wheel4');g.mouse.click(q[0],q[1]);ck('back to 1',ev("qwp")==0)
        g.mouse.click(20,60);ck('tap out closes',not ev("!!QW"))
        ev("window.hit=0;QWP[0][1][4][2]=()=>window.hit=1");g.mouse.move(338,540);g.mouse.down();g.mouse.move(q[0]+20,q[1]+60,steps=5);g.mouse.move(q[0],q[1]+120,steps=5);g.wait_for_timeout(100);ck('slide sel',ev("QW&&QW.sel")==4,ev("QW&&QW.sel"));sh('V_slide');g.mouse.up();ck('let go starts',ev("window.hit")==1)
        g.mouse.click(338,540);g.wait_for_timeout(200);g.click('#qwb [data-k=menu]');ck('menu',not ev("$('menu').hidden"));sh('V_menu');ev("$('menu').hidden=true")
        g.mouse.click(338,540);g.wait_for_timeout(200);g.click('#qwb [data-k=map]');g.wait_for_timeout(600);ck('map',not ev("$('map').hidden"));g.evaluate("$('mapx')?$('mapx').click():$('map').hidden=true");ev("$('map').hidden=true")
        ev("toRoad(0,0,0);car.v=15;const b=0;COP={x:car.x-Math.cos(car.yaw)*13,z:car.z-Math.sin(car.yaw)*13,y:car.y,yaw:car.yaw,v:15,tr:[],k:0,t:0,far:0,lim:11,sp:47}");run(4)
        for i in range(12):ev("COP&&(COP.x=car.x-Math.cos(car.yaw)*13,COP.z=car.z-Math.sin(car.yaw)*13);car.v=15");run(1)
        g.wait_for_timeout(600);sh('V_cop');ck('mirror',ev("(()=>{const d=mirr.getContext('2d').getImageData(200,70,1,1).data;return d[0]+d[1]+d[2]})()")>40);ev("COP=null;copW=1e9;goal(null);car.v=0");run(6)
        ev("$('next');S.goal={n:'Idaho Springs',lat:39.742,lon:-105.513};S.route=null");run(10);sh('V_route');ev("S.goal=null");ev("door()");g.wait_for_timeout(200);run(60);ck('out',ev("S.foot"));sh('V_foot')
        ev("S.foot=false;hudMode();flyMode()");run(30);sh('V_fly');ev("flyMode()");run(40)
        for w,h in [(412,690),(360,600),(780,360)]:
            g.set_viewport_size(dict(width=w,height=h));ev("car.v=12");run(4);ev("cruise.hidden=boost.hidden=false");sh(f'V_{w}')
            print(w,h,ev("""(()=>{const R=['star','mph','fuel','pad','gas','brake','door','cruise','boost','cash','where','goal'].map(i=>[i,$(i)]).filter(q=>q[1]&&!q[1].hidden).map(([i,e])=>[i,e.getBoundingClientRect()]).filter(q=>q[1].width>1),o=[];for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const a=R[i][1],b=R[j][1];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)o.push(R[i][0]+'x'+R[j][0])}return o.join(' ')||'no overlap'})()"""))
        ev("qwOpen()");g.wait_for_timeout(300);sh('V_wheelL');g.set_viewport_size(dict(width=390,height=780));ev("qwShut()")
    if W('cop'):
        ev("toRoad(0,0,0);car.v=15;COP={x:car.x-Math.cos(car.yaw)*13,z:car.z-Math.sin(car.yaw)*13,y:car.y,yaw:car.yaw,v:15,tr:[],k:0,t:0,far:0,lim:11,sp:47}")
        for i in range(18):ev("COP&&(COP.x=car.x-Math.cos(car.yaw)*13,COP.z=car.z-Math.sin(car.yaw)*13,COP.yaw=car.yaw);car.v=15");run(1)
        g.wait_for_timeout(600);sh('V_cop');ev("COP=null;copW=1e9;goal(null);car.v=0");run(3);ev("S.foot=true;hudMode()");run(2);sh('V_foot2');ev("S.foot=false;hudMode()")
    if W('art'):
        import os
        def art(k):ev("white(0);$('ui').style.visibility='hidden';$('sheet').hidden=$('memory').hidden=true;$('toast').hidden=true");g.screenshot(path=f'/home/claude/mk/w/{k}.jpg',type='jpeg',quality=90);print(k)
        g.set_viewport_size(dict(width=360,height=360));ev("S.foot=true;hudMode();guy.x=car.x+6;guy.z=car.z+6;miles0=miles;BF={P:bfTrail(),st:'trail',n:0,t:0}");run(4)
        for i in range(3):
            ev("(()=>{const q=BF&&BF.P.at(-3);if(q){guy.x=q.x;guy.z=q.z;guy.y=world.land(q.x,q.z)}})()");run(3)
            if ev("BF&&BF.st")=='seen':break
        ev("S.look=Math.atan2(BF.an.z-guy.z,BF.an.x-guy.x);S.tilt=.1;S.eyes=true;camNow=null");run(3);ev("S.look=Math.atan2(BF.an.z-guy.z,BF.an.x-guy.x)");run(1);art('bfoot');ev("S.eyes=false;BF=null;S.foot=false;hudMode();toRoad(0,0,0);openGate('dino')");run(30)
        ev("car.yaw=Math.atan2(GATE.z-car.z,GATE.x-car.x);car.x=GATE.x-Math.cos(GATE.yaw)*22;car.z=GATE.z-Math.sin(GATE.yaw)*22;car.yaw=GATE.yaw;settle(1);camNow=null;S.look=0");run(5);art('gate');ev("GATE=null;toRoad(0,0,0);S.foot=true;hudMode();POOL={x:car.x+14,z:car.z+14,y:world.land(car.x+14,car.z+14),n:'T'};HOOK.clr=()=>[car.x+14,car.z+14,22];startRide('horse');guy.x=POOL.x;guy.z=POOL.z;RI.k='kayak'");run(2);ev("RI&&(RI.k='kayak',RI.K=RIDES.kayak,guy.x=POOL.x,guy.z=POOL.z,guy.y=POOL.y+.1,S.look=RI.yaw-.9,S.tilt=.22)");run(1);art('kayak');ev("RI&&(RI.k='horse',RI.K=RIDES.horse,endRide(true));POOL=null;HOOK.clr=null;S.foot=false;hudMode()");ev("GATE=null");tm('2026-08-19T04:00:00Z');ev("HO.off=1;fireworks(60);S.cam=0;S.tilt=-.2");run(130)
        ev("HO.shells.forEach(s=>0)");run(1);art('fire')
    print('gl',ev('gl.getError()'));b.close()
