from t1 import *
import cv2,numpy as np
clips=sys.argv[1].split(',')
with sync_playwright() as p:
    b,g=page(p,300,300);ev=g.evaluate;g.wait_for_function("SU&&MOV.c");ev("J.tours={asked:1,engine:1,time:1};S.gx=1;clockOf=()=>Date.parse('2026-08-18T19:00:00Z');realWeather=()=>{};WX.kind='clear';skyTick();0")
    ev("document.querySelectorAll('#ui,#snk,.capt').forEach(e=>e.style.visibility='hidden')")
    ev("door();for(let i=0;i<60;i++){S.anim=null;tick(.05,performance.now()/1000)};window.gx=guy.x;window.gz=guy.z")
    ev("film({len:1e9,X:guy.x,Z:guy.z,clear:9,dof:0,cap:[[0,'']],on(){},cam(){const a=guy.yaw+(window.VA??.9);return[[Math.cos(a)*3.6,guy.y+1.5,Math.sin(a)*3.6],[0,guy.y+(window.VH??.85),0],.85]},end(){}})")
    rows=[]
    for c in clips:
        I=[]
        for i in range(8):
            ev("([k,u])=>{SUA.set(k,u,0);SU.force=[1,0,0,0];guy.x=gx;guy.z=gz;guy.y=world.land(gx,gz);tick(.02,performance.now()/1000);tick(.02,performance.now()/1000)}",[c,i/(8 if c in('walk','run','sneak','crouch','limp','hurt','dino','chick','zomb') else 7)]);g.screenshot(path='m_.png');I.append(cv2.imread('m_.png')[20:280,50:250])
        rows.append(np.hstack(I))
    print(ev("gl.getError()"));cv2.imwrite('mvt.jpg',np.vstack(rows));b.close()
