from t1 import *
import cv2,numpy as np
W,H=(390,760)
with sync_playwright() as p:
    b,g=page(p,W,H);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0")
    I=[]
    def sh(n):g.screenshot(path='sw_.png');I.append(cv2.resize(cv2.imread('sw_.png'),(300,585),interpolation=3));print(n,ev("JSON.stringify([gl.getError(),Y&&Y.k,CUT&&+CUT.t.toFixed(1),$('cap').textContent,Y&&Y.gap|0,Y&&Y.hp|0,Y&&Y.ufo&&Y.ufo.map(u=>u.on)])"),flush=True)
    def to(t):ev("t=>{const r=render;render=()=>{};while(CUT&&CUT.t<t-.1)tick(.05,performance.now()/1000);render=r;tick(.05,performance.now()/1000);tick(.05,performance.now()/1000)}",t)
    if sys.argv[1]=='film':
        ev("scene4(true)");g.wait_for_function("CUT",timeout=90000);time.sleep(1)
        for t in(1.6,2.6,4.5,6.3,8,9.8,11.8,12.8,14.8,16.8,19,21.8):to(t);sh(t)
    else:
        ev("scene4(true)");g.wait_for_function("CUT",timeout=90000);time.sleep(1);ev("endFilm()")
        ev("""window.DR=()=>{const r=world.nearestRoad(car.x,car.z);if(!r)return;const P=r.L.pts,f=Math.cos(car.yaw)*P[r.i][3]+Math.sin(car.yaw)*P[r.i][4]>0?1:-1;let i=r.i,d=0;while(i+f>0&&i+f<P.length-1&&d<14){d+=Math.hypot(P[i+f][0]-P[i][0],P[i+f][1]-P[i][1]);i+=f}const a=Math.atan2(P[i][1]-car.z,P[i][0]-car.x);inp.x=clampN(wrapA(a-car.yaw)*2,-1,1);inp.gas=car.v<20?1:.2};window.AD=n=>{const r=render;render=()=>{};for(let i=0;i<n*30;i++){DR();tick(1/30,performance.now()/1000);if(Y){Y.box=0;Y.hp=Math.max(Y.hp,60)}}render=r;tick(.03,performance.now()/1000)};0""")
        if sys.argv[1]!='portal':
            for n in(4,14,14,5,6,8):ev("n=>AD(n)",n);sh('c')
        else:ev("n=>AD(n)",float(sys.argv[2]) if len(sys.argv)>2 else 5);ev("ufoTick(31);Y.uGo=1")
        ev("if(Y&&Y.k!='portal')portalFilm()")
        for t in(4.2,5.1,9.2,10.6,11.8,12.9,13.5,14.4,20.4,21.6,22.6,23.9):to(t);sh(t)
        if sys.argv[1]=="chase":ev("(()=>{const r=render;render=()=>{};while(CUT)tick(.05,performance.now()/1000);render=r})()");time.sleep(2);sh('end');print(ev("JSON.stringify([J.act,!!HOOK.realm,$('sheetT')?.textContent])"))
    while len(I)%6:I.append(I[0]*0)
    cv2.imwrite('sw.jpg',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]));b.close()
