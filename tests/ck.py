from t1 import *
import cv2,numpy as np
I=[]
with sync_playwright() as p:
  for W,H in((390,820),(820,390)):
    b,g=page(p,W,H);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;S.gx=1;0")
    ev("scene1(1);0");g.wait_for_function("X1&&X1.s",timeout=90000);time.sleep(1.5)
    ev("(()=>{const r=SPC.begin;for(let i=0;i<60;i++){X1.hp=100;s1Tick(.05,1)}X1.in.fire=1;X1.sv[0]=6;for(let i=0;i<6;i++)s1Tick(.03,1);X1.in.fire=0})()")
    def sh():
        ev("s1Tick(.03,1)");g.screenshot(path='ck.png');x=cv2.imread('ck.png');x=cv2.resize(x,(300,630) if H>W else (820,390));I.append(x)
    sh();ev("X1.hp=100;for(let i=0;i<140;i++){X1.hp=100;s1Tick(.05,1)}");sh();ev("X1.hp=20;for(let i=0;i<3;i++)s1Tick(.04,1);X1.hp=20;X1.hurt=.8");sh();ev("COCK.set(false);X1.hp=20;for(let i=0;i<6;i++){X1.hp=20;s1Tick(.04,1)}");sh();print(ev("JSON.stringify([gl.getError(),X1.lost])"));b.close()
a=np.hstack(I[:4]);c=np.vstack([np.hstack(I[4:6]),np.hstack(I[6:8])]);c=cv2.resize(c,(1200,int(c.shape[0]*1200/c.shape[1])));cv2.imwrite('ck.jpg',np.vstack([a,c]))
