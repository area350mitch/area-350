from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;I=[];errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]))
    def shot(): ev("$('sheet').hidden=true;$('memory').hidden=true");g.screenshot(path='lk_.png');I.append(cv2.imread('lk_.png'))
    def T(n,d=.05): ev(f"for(let i=0;i<{n};i++)tick({d},1)")
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1,gun:1,rngDone:1,gFirst:1,gHits:10,smile1:1,p3:3,legs:2};J.parts=['barrel'];0");g.wait_for_timeout(1500)
    ev("enterRealm(baseRoom());Object.assign(guy,{x:6,z:0,yaw:0})");T(10);print(ev("R_.action()&&R_.action()[0]"));ev("R_.action()[1]()");T(5);print(ev("[J.act.p4,$('goalT').textContent]"));ev("leaveRealm()");T(5)
    ev("enterRealm(iceLake());S.look=Math.PI");T(10);shot()
    ev("Object.assign(guy,{x:20,z:0})");T(10);print(ev("[ICE.st]"));T(30);shot();print(ev("[ICE.st,ICE.h,CRH.hp]"))
    ev("GN.aimOn=true")
    for k in range(40):
        st=ev("ICE.st")
        if st=='up':
            ev("(()=>{const dx=ICE.x-guy.x,dz=ICE.z-guy.z,dy=2.4-(guy.y+1.68);S.look=Math.atan2(dz,dx);S.tilt=(.08-Math.atan2(dy,Math.hypot(dx,dz)))/.9})()");T(2);ev("gFire(false)")
            if k<6: shot()
        T(6)
        if ev("ICE.dead"): break
    print('ice',ev("[ICE.st,ICE.hp,CRH.hp,J.act.iceDead]"))
    ev("GN.aimOn=false;CRH.hp=100;CRH.down=0;POSE.k=null;Object.assign(guy,{x:ILEG[0].x-2,z:ILEG[0].z})");T(3);print(ev("R_.action()&&R_.action()[0]"));ev("R_.action()[1]()");ev("(()=>{while(CUT&&CUT.t<3)tick(.05,1)})()");shot();ev("(()=>{while(CUT)tick(.05,1)})()")
    ev("Object.assign(guy,{x:ILEG[1].x-2,z:ILEG[1].z})");T(3);ev("R_.action()[1]()");ev("(()=>{while(CUT)tick(.05,1)})()")
    ev("leaveRealm()");T(5);print(ev("[J.act.p4,J.act.legsI]"))
    ev("enterRealm(baseRoom());Object.assign(guy,{x:2,z:4.5,yaw:-.3});S.look=-.3");T(40);shot();print(ev("[J.act.p4,J.act.legs,$('goalT').textContent]"))
    print(errs[:5])
    cv2.imwrite('lk.jpg',cv2.resize(np.hstack(I),None,fx=.33,fy=.33));b.close()
