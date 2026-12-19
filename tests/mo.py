from t1 import *
import cv2,numpy as np
back=sys.argv[1]=='back';ts=[float(x) for x in sys.argv[2].split(',')];W,H=(390,760)
with sync_playwright() as p:
    b,g=page(p,W,H);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0")
    print(ev("(()=>{const A=SU.A,c={};for(let i=0;i<SU.h.n;i++){const P=[SU.P[i*3],SU.P[i*3+1],SU.P[i*3+2]];if(Math.abs(P[0])<.08&&P[1]>1.28&&P[1]<1.42&&P[2]>.05){for(let j=0;j<3;j++){const w=A.bw[i*3+j];if(w){const q=A.bi[i*3+j];c[q]=(c[q]||0)+w}}c.z=Math.max(c.z||0,P[2])}}return JSON.stringify(c)})()"))
    ev('scene2()');g.wait_for_function("CUT",timeout=90000);time.sleep(.5)
    ev("(()=>{const r=render;render=()=>{};while(CUT&&Y.k=='land')tick(.05,performance.now()/1000);render=r})()");ev("ORB.v=[0,0,0];grabFilm()")
    if back:ev("(()=>{const r=render;render=()=>{};while(CUT.t<18)tick(.05,performance.now()/1000);render=r;endFilm=endFilm;CUT=null;morphBack()})()")
    I=[]
    for t in ts:
        ev("t=>{const r=render;render=()=>{};while(CUT&&CUT.t<t-.08)tick(.033,performance.now()/1000);render=r;tick(.033,performance.now()/1000);tick(.033,performance.now()/1000)}",t);g.screenshot(path='mo_.png');I.append(cv2.resize(cv2.imread('mo_.png'),(330,643),interpolation=3));print(t,ev("JSON.stringify([gl.getError(),CUT&&+CUT.t.toFixed(1),$('cap').textContent])"),flush=True)
    while len(I)%6:I.append(I[0]*0)
    cv2.imwrite(sys.argv[3] if len(sys.argv)>3 else 'mo.jpg',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]));b.close()
