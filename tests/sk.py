from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    b,g=page(p,390,844) if len(sys.argv)>1 else page(p,600,620);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0");I=[];ev("CRW.load()")
    if len(sys.argv)>1:
        ev("""(()=>{const s=scene3;scene3=()=>{window.S3=1};})()""");ev("scene2();0");g.wait_for_function("CUT&&Y&&Y.C",timeout=90000);ev("CUT=null;SND.stop&&SND.stop();Y.k='grab';walkFilm();0");g.wait_for_function("CUT&&CUT.len<8",timeout=30000)
        for t in(1.2,2.4,3.8,5,6.4):
            ev("t=>{const r=render;render=()=>{};while(CUT&&CUT.t<t-.1)tick(.05,performance.now()/1000);render=r;tick(.05,performance.now()/1000);tick(.05,performance.now()/1000)}",t);g.screenshot(path='b_.png');I.append(cv2.imread('b_.png'))
        cv2.imwrite('sk.jpg',np.hstack([cv2.resize(x,(380,393) if x.shape[1]>500 else (340,736)) for x in I]));b.close();sys.exit()
    ev("scene3()");g.wait_for_function("Y&&Y.k=='sneak'",timeout=90000);ev("for(let i=0;i<20;i++){tick(.05,performance.now()/1000);Y.det=0}");i=0
    for n in range(4):
        ev("n=>{const a=SEEK.l[n];a.w=0;a.v=1.1;a.ph=1.2+n;const d=n==2?5.6:5;guy.x=a.x+(Y.C.x-a.x)/a.r*d;guy.z=a.z+(Y.C.z-a.z)/a.r*d;guy.y=world.land(guy.x,guy.z);guy.v=0;S.look=Math.atan2(a.z-guy.z,a.x-guy.x)+.22;S.tilt=.06;camNow=null;Y.det=0;tick(.03,1);Y.det=0;tick(.03,1)}",n);g.screenshot(path='b_.png');I.append(cv2.imread('b_.png'))
    ev("(()=>{const m=Y.m;m.x=Y.C.x;Y.st='fire';Y.stT=99;Y.t=.3;for(let i=0;i<40;i++){tick(.05,1);Y.det=0}guy.x=m.x+Math.cos(m.yaw+.9)*2;guy.z=m.z+Math.sin(m.yaw+.9)*2;S.look=m.yaw+.9+Math.PI+.35;S.tilt=.1;camNow=null;tick(.02,1);Y.det=0;tick(.02,1)})()");g.screenshot(path='b_.png');I.append(cv2.imread('b_.png'))
    cv2.imwrite('sk.jpg',np.hstack([cv2.resize(x,(400,413)) for x in I]));b.close()
