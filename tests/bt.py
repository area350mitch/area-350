from t1 import *
import cv2,numpy as np
W,H=(390,760)
with sync_playwright() as p:
    b,g=page(p,W,H);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0");I=[]
    def sh(n):g.screenshot(path='b_.png');I.append(cv2.resize(cv2.imread('b_.png'),(330,643),interpolation=3));print(n,ev("JSON.stringify([gl.getError(),Y&&Y.k,$('toast').textContent,Y&&Y.hp,SHOTS.length])"),flush=True)
    R="const r=render;render=()=>{};"
    ev('scene2()');g.wait_for_function("CUT",timeout=90000);time.sleep(1)
    ev("(()=>{%swhile(CUT)tick(.05,performance.now()/1000);render=r;S.look=Math.atan2(ORB.z-guy.z,ORB.x-guy.x)+2.6;S.tilt=.35;camNow=null;tick(.03,1);tick(.03,1)})()"%R);sh('trench')
    ev("(()=>{%sS.look=Math.atan2(ORB.z-guy.z,ORB.x-guy.x);for(let i=0;i<45;i++){inp.y=-1;inp.run=1;tick(.033,performance.now()/1000)}render=r;camNow=null;tick(.03,1);tick(.03,1)})()"%R);sh('limp')
    ev("(()=>{%sguy.x=ORB.x-1.6;guy.z=ORB.z;stopInp();ORB.v=[0,0,0];Y.slip=1;S.look=.5;camNow=null;for(let i=0;i<4;i++)tick(.03,1);render=r;ORB.v=[0,0,0];tick(.01,1)})()"%R);sh('lean')
    ev("(()=>{%sif(Y.k=='orb')grabFilm();while(CUT)tick(.05,performance.now()/1000);render=r})()"%R);g.wait_for_function("Y&&Y.k=='sneak'",timeout=60000)
    ev("(()=>{%sfor(let i=0;i<60;i++){tick(.05,performance.now()/1000);Y.det=0}render=r;const a=SEEK.l[0];a.g=Math.atan2(guy.z-Y.C.z,guy.x-Y.C.x)+.5;tick(.03,1);S.look=Math.atan2(a.z-guy.z,a.x-guy.x);S.tilt=.12;camNow=null;tick(.03,1);tick(.03,1)})()"%R);sh('seek far')
    ev("(()=>{const a=SEEK.l[0];a.r=Math.hypot(guy.x-Y.C.x,guy.z-Y.C.z)+3;a.g=Math.atan2(guy.z-Y.C.z,guy.x-Y.C.x)+.14;tick(.03,1);S.look=Math.atan2(a.z-guy.z,a.x-guy.x);camNow=null;tick(.03,1);tick(.03,1)})()");sh('seek near')
    ev("(()=>{const m=Y.m;guy.x=m.x+Math.cos(m.yaw)*2.6;guy.z=m.z+Math.sin(m.yaw)*2.6;S.look=m.yaw+Math.PI;S.tilt=.1;camNow=null;Y.det=0;tick(.02,1);Y.det=0;tick(.02,1)})()");sh('mug')
    ev("(()=>{%sstartTruck();for(let i=0;i<160&&Y.k=='key';i++){tick(.05,performance.now()/1000);if(Y.glow>=1)break}fleeGo();for(let i=0;i<40;i++){inp.gas=1;tick(.05,performance.now()/1000)}render=r;S.look=2.6;camNow=null;tick(.03,1);tick(.03,1)})()"%R);sh('flee')
    ev("scene4()");g.wait_for_function("CUT",timeout=60000);time.sleep(1)
    ev("(()=>{%sendFilm();S.look=0;for(let i=0;i<150;i++){const R=world.nearestRoad(car.x,car.z),P=R.L.pts,f=Math.cos(car.yaw)*P[R.i][3]+Math.sin(car.yaw)*P[R.i][4]>0?1:-1;let j=R.i,d=0;while(j+f>0&&j+f<P.length-1&&d<14){d+=Math.hypot(P[j+f][0]-P[j][0],P[j+f][1]-P[j][1]);j+=f}const a=Math.atan2(P[j][1]-car.z,P[j][0]-car.x);inp.x=clampN(wrapA(a-car.yaw)*2,-1,1);inp.gas=car.v<14?1:0;tick(1/30,1);Y.box=0;Y.hp=90}Y.t=31;render=r;for(let i=0;i<45;i++){tick(1/30,performance.now()/1000)};armBlast();tick(.03,1);tick(.05,1)})()"%R);sh('blast')
    ev("(()=>{for(let i=0;i<9;i++)tick(.033,performance.now()/1000);Y.hp-=8;tick(.02,1);tick(.02,1)})()");sh('shield')
    while len(I)%5:I.append(I[0]*0)
    cv2.imwrite('bt.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]));b.close()
