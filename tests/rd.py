from t1 import *
import cv2,numpy as np
D=.05
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;I=[]
    def shot(): ev("$('sheet').hidden=true");g.screenshot(path='rd_.png');I.append(cv2.imread('rd_.png'))
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1};S.gx=1;clockOf=()=>Date.parse('2026-12-20T05:30:00Z');skyTick();CRW.load();0");g.wait_for_timeout(1500)
    for k in range(30):
        r=ev("(()=>{for(let i=0;i<10&&!RDR.f;i++)tick(.1,1);return RDR.f?[Math.round(Math.hypot(RDR.f.x-car.x,RDR.f.z-car.z)),J.act.fac]:null})()")
        if r: break
        g.wait_for_timeout(2000)
    print(k,r)
    # stand near the facility, outside the fence, facing it
    ev("(()=>{const f=RDR.f,p=facAt(f,[45,6]);S.foot=true;Object.assign(guy,{x:p[0],z:p[1],y:world.land(p[0],p[1])});S.look=f.yaw+Math.PI;S.tilt=.1;camNow=null;for(let i=0;i<40;i++)tick(.05,1)})()")
    g.wait_for_timeout(2500);ev("for(let i=0;i<5;i++)tick(.05,1)");shot();print(ev("[$('goalT').textContent,RDR.g.map(q=>[Math.round(q.x),q.seen.toFixed(1)]),gl.getError()]"))
    ev("for(let i=0;i<60;i++)tick(.05,1)");shot();print(ev("[$('goalT').textContent,RDR.sus,RDR.alarm]"))
    ev("(()=>{const f=RDR.f,p=facAt(f,[-21,0]);Object.assign(guy,{x:p[0],z:p[1],y:world.land(p[0],p[1])});S.look=f.yaw;camNow=null;J.act.rdW=1;for(let i=0;i<20;i++)tick(.05,1)})()");shot();print(ev("[$('goalT').textContent,J.act.rdV,RDR.sus,RDR.alarm]"))
    ev("J.act.rd=2;J.act.rdV=1;enterRealm(baseRoom());Object.assign(guy,{x:23,z:-.5});for(let i=0;i<5;i++)tick(.05,1)");print(ev("R_.action()&&R_.action()[0]"));ev("planFilm();0")
    for t in [3,7,12]:
        ev(f"(()=>{{while(CUT&&CUT.t<{t})tick(.05,1)}})()");shot()
    cv2.imwrite('rd.jpg',cv2.resize(np.hstack(I),None,fx=.5,fy=.5));b.close()
