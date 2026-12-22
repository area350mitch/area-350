from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;I=[];errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]))
    def shot(): ev("$('sheet').hidden=true;$('memory').hidden=true");g.screenshot(path='gn_.png');I.append(cv2.imread('gn_.png'))
    def T(n,d=.05): ev(f"for(let i=0;i<{n};i++)tick({d},1)")
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1};J.parts=['barrel','scope','battery'];0");g.wait_for_timeout(1500)
    ev("enterRealm(baseRoom());Object.assign(guy,{x:BENCH.x,z:BENCH.z+1.6,yaw:-1.57});S.look=-1.57");T(10)
    print(ev("R_.action()&&R_.action()[0]"));ev("R_.action()[1]()")
    for t in [1,3,5,7,10,12.5,15]:
        ev(f"(()=>{{while(CUT&&CUT.t<{t})tick(.05,1)}})()");shot()
    ev("(()=>{while(CUT)tick(.05,1)})()");T(5)
    print(ev("[J.act.gun,$('goalT').textContent]"))
    ev("Object.assign(guy,{x:LANE.x,z:LANE.z,yaw:Math.PI});S.look=Math.PI;S.tilt=0");T(10)
    print(ev("$('goalT').textContent"))
    ev("GN.aimOn=true");T(12);shot()
    def aimAt(i): ev(f"(()=>{{const t=GN.tg[{i}];const dx=t.x-guy.x,dz=t.z-guy.z,dy=t.y-(guy.y+1.68);S.look=Math.atan2(dz,dx);const p=Math.atan2(dy,Math.hypot(dx,dz));S.tilt=(.08-p)/.9;}})()")
    aimAt(0);T(3);ev("gFire(false)");T(2);shot();T(10);shot();T(50)
    print(ev("[J.act.gFirst,GN.tg.filter(t=>t.dead).length,POSE.k]"))
    ev("GN.aimOn=true");T(10)
    for i in range(1,7):
        for k in range(4):
            if ev(f"GN.tg[{i}].dead"): break
            aimAt(i);T(8);ev("gFire(false)");T(2)
            if i==3 and k==0: shot()
            if ev("GN.ammo")==0: T(30)
    ev("GN.zoom=1");aimAt(6);T(10);shot();ev("GN.zoom=0")
    T(40);print(ev("[GN.tg.filter(t=>t.dead).length,J.act.rngDone,J.act.rngStars,GN.shots,GN.hits]"))
    ev("$('sheet').hidden=true;staticFilm()")
    for t in [2,6,9,12]:
        ev(f"(()=>{{while(CUT&&CUT.t<{t})tick(.05,1)}})()");shot()
    ev("(()=>{while(CUT)tick(.05,1)})()");print(ev("[J.act.p3,$('goalT').textContent]"))
    print(errs[:5])
    cv2.imwrite('gn.jpg',cv2.resize(np.hstack(I),None,fx=.3,fy=.3));b.close()
