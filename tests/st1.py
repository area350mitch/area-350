from t1 import *
import cv2,numpy as np
W,H=(760,480)
with sync_playwright() as p:
    b,g=page(p,W,H);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0")
    ev("scene4(true)");g.wait_for_function("CUT",timeout=90000);time.sleep(1)
    ev("(()=>{const r=render;render=()=>{};while(CUT&&CUT.t<4.4)tick(.05,performance.now()/1000);render=r})()")
    print(ev("(()=>{window.AA=Y.swat&&0;return Object.keys(Y).join()})()"))
    I=[]
    for k in (1,):
        for a in (.75,2.3):
            ev("""([k,a])=>{const c0=Y.sus[0];Y.sus.length=1;const x=c0.x,z=c0.z;c0.sk=k;c0.vis=true;const R=k==6?11:k==2?9.5:8;CUT.on=()=>{};CUT.glow=()=>{};CUT.dof=0;CUT.len=99;CUT.cam=()=>{const X=c0.x-cx(),Z=c0.z-cz(),y=c0.y,g=c0.yaw+a;return[[X+Math.cos(g)*R,y+2.3,Z+Math.sin(g)*R],[X,y+1.4,Z],.72]};tick(.02,performance.now()/1000);tick(.02,performance.now()/1000)}""",[k,a])
            g.screenshot(path='st_.png');I.append(cv2.imread('st_.png'))
    print(ev('SWT.text.length+" "+JSON.stringify(Object.keys(SWT.text[1]||{}))+" "+Math.hypot(Y.sus[0].x-cx(),Y.sus[0].z-cz())+gl.getError()+[...(SWT.text[1]||{n:0}).n+""]'));cv2.imwrite('st1.jpg',I[0]);b.close()
