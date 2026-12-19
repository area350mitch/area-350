from t1 import *
with sync_playwright() as p:
    b,g=page(p,330,330);ev=g.evaluate;ev(SETTLE);g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;document.body.style.setProperty('--x',1);clockOf=()=>Date.parse('2026-06-20T12:30-06:00');skyTick();for(let i=0;i<90;i++)blend(.1);$('ui').style.display='none';S.foot=true;guy.x=car.x+8;guy.z=car.z+30;guy.y=world.land(guy.x,guy.z);guy.yaw=0;guy.v=0;const L=[LIE,LIFT,PUSH,FOURS,HALF,HUNCH,STAND];window.PZS=i=>{poseOn(L[i]);SU.w=[1,0,0,0];HOOK.cam=()=>lookCam([.4,guy.y+1.1,3.6],[.3,guy.y+.6,0],.7);const r=HOOK.cam;CUT={cam:()=>[[.4,guy.y+1.1,3.4],[.3,guy.y+.6,0],.7],t:0};for(let k=0;k<3;k++)render(k,.02);CUT=null};0")
    import cv2,numpy as np;I=[]
    for i in range(7):ev("i=>PZS(i)",i);g.screenshot(path='pz.png');I.append(cv2.imread('pz.png'))
    I.append(I[0]*0);cv2.imwrite('pz.jpg',np.vstack([np.hstack(I[:4]),np.hstack(I[4:])]));b.close()
