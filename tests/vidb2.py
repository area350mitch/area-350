from t1 import *
D=1/10
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;n=[0]
    def shot(): g.screenshot(path='vf/c/%05d.jpg'%n[0],type='jpeg',quality=85);n[0]+=1
    ev("$('sheet').hidden=true;GD=null;J.askedSpark=1;S.gx=1;0")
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
