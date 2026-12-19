from t1 import *
import cv2,numpy as np
which=sys.argv[1];ts=[float(x) for x in sys.argv[2].split(',')];W,H=(390,760)
with sync_playwright() as p:
    b,g=page(p,W,H);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0")
    ev({'crash':'scene2()','grab':'scene2()'}[which]);g.wait_for_function("CUT",timeout=90000);time.sleep(.5)
    if which=='grab':
        ev("(()=>{const r=render;render=()=>{};while(CUT&&Y.k=='land')tick(.05,performance.now()/1000);render=r})()");print(ev("JSON.stringify([Y.k,Math.hypot(ORB.x-guy.x,ORB.z-guy.z),AL.l.length])"));ev("S.look=Math.atan2(ORB.z-guy.z,ORB.x-guy.x);camNow=null;tick(.03,1);tick(.03,1)");g.screenshot(path='cr_o.png');ev("ORB.v=[0,0,0];grabFilm()")
    I=[]
    for t in ts:
        ev("t=>{const r=render;render=()=>{};while(CUT&&CUT.t<t-.1)tick(.05,performance.now()/1000);render=r;tick(.05,performance.now()/1000);tick(.05,performance.now()/1000)}",t);g.screenshot(path='cr_.png');I.append(cv2.resize(cv2.imread('cr_.png'),(300,585),interpolation=3));print(t,ev("JSON.stringify([gl.getError(),CUT&&+CUT.t.toFixed(1),$('cap').textContent,[guy.x,guy.y,guy.z].map(v=>+v.toFixed(1)),[ORB.x,ORB.y,ORB.z].map(v=>+v.toFixed(1))])"),flush=True)
    while len(I)%6:I.append(I[0]*0)
    cv2.imwrite('cr.jpg',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]));b.close()
