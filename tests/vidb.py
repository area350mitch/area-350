from t1 import *
D=1/12
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;n=[0]
    def shot(): g.screenshot(path='vf/b/%05d.jpg'%n[0],type='jpeg',quality=85);n[0]+=1
    ev("$('sheet').hidden=true;GD=null;J.askedSpark=1;S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0");ev("scene4(true);0");g.wait_for_function("CUT&&CUT.len>20",timeout=120000);ev("endFilm();0")
    ev("(()=>{const U=upRoad(),p=onLine(U,10);car.x=p.x;car.z=p.z;car.yaw=p.yaw;car.v=15;settle(1);camNow=null;Y.t=57.9;const r=render;render=()=>{};let n=0;while(n++<3000&&!(RAM.on&&RAM.r<40))tick(.033,performance.now()/1000);render=r})()")
    # last seconds of the road block, portal, tunnel, brake
    for i in range(int(14/D)):
        ev(f"(()=>{{if(CUT&&CUT.brk&&CUT.t>1.2&&!window.BK)window.BK=1,CUT.brk();tick({D},performance.now()/1000)}})()");shot()
        if ev("!!(CUT&&CUT.len==16)"):break
    g.wait_for_function("CUT&&CUT.len==16",timeout=60000)
    while ev("!!(CUT&&CUT.len==16)"):
        ev(f"tick({D},performance.now()/1000)");shot()
    for i in range(int(9/D)):
        ev(f"tick({D},performance.now()/1000)");shot()
    ev("CUT&&endFilm();if(R_)leaveRealm(true);0")
    # the bunker wall
    ev("J.act={...J.act,base:1};enterRealm(baseRoom());Object.assign(guy,{x:15,z:1});S.look=0;S.tilt=.12;0")
    for i in range(int(3.5/D)):
        ev(f"inp.y=guy.x<21.3?-1:0;tick({D},1)");shot()
    ev("inp.y=0;R_.action()[1]()")
    for i in range(int(4/D)):
        ev(f"tick({D},1)");shot()
    ev("$('sheet').hidden=true;leaveRealm(true);0")
    # the camper
    ev("loadPeople();0");g.wait_for_function("PP",timeout=60000)
    ev("(()=>{const U=upRoad(),p=onLine(U,10);car.x=p.x;car.z=p.z;car.yaw=p.yaw;car.v=14;settle(1);camNow=null;S.foot=false;CMP.wait=0;Math.random=()=>.1;for(let i=0;i<40&&!CMP.m;i++){car.v=14;tick(.05,1)}})()")
    for i in range(int(11/D)):
        ev(f"(()=>{{inp.gas=CMP.st<3?1:0;inp.brake=CMP.st>=2&&Math.hypot(car.x-CMP.m.x,car.z-CMP.m.z)>14?0:0;tick({D},1)}})()");shot()
    b.close()
