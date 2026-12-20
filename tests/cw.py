from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    b,g=page(p,900,420);ev=g.evaluate;g.wait_for_function("SU&&MOV.c");ev("CRW.load()");ev("J.tours={asked:1,engine:1,time:1};S.gx=1;clockOf=()=>Date.parse('2026-08-18T18:30:00Z');realWeather=()=>{};WX.kind='clear';skyTick();0")
    print(ev("gl.getError()"));ev("document.querySelectorAll('#ui,#snk').forEach(e=>e.style.visibility='hidden')")
    ev("""(()=>{window.L=[1,2,3,4,7,8,9,10,11,12].map((k,i)=>({k,i,ph:i,x:0,z:0,y:0,yaw:0,go:window.GO||0,sp:0,aim:1}));HOOK.draw.push(()=>{for(const a of L)CRW.draw(a)});
      film({len:1e9,X:car.x,Z:car.z,clear:12,dof:0,cap:[[0,'']],on(){const c=Math.cos(car.yaw),s=Math.sin(car.yaw);L.forEach((a,i)=>{const f=9,q=(i-4.5)*1.45;a.x=car.x+c*f-s*q;a.z=car.z+s*f+c*q;a.y=world.ground(a.x,a.z);a.yaw=car.yaw+(window.YW??.8)})},cam(){const c=Math.cos(car.yaw),s=Math.sin(car.yaw);return[[c*20,car.y+2,s*20],[c*9,car.y+1.2,s*9],.62]},end(){}})})()""")
    I=[]
    for go,sp in((0,0),(1,1.2),(1,1.2),(1,1.2),(1,4.2),(1,4.2)):
        ev("([g,s])=>{L.forEach(a=>{a.go=g;a.sp=a.k<7?Math.min(s,1.6):s});const n0=performance.now.bind(performance);window.PN=(window.PN||0);const r=render;for(let i=0;i<9;i++){window.PN+=40;performance.now=()=>n0()+PN;render=i==8?r:()=>L.forEach(a=>MOV.c&&RIGS[a.k]&&crewPose(a));tick(.04,performance.now()/1000)}render=r}",[go,sp]);g.screenshot(path='m_.png');I.append(cv2.imread('m_.png')[100:380])
    print(ev("gl.getError()"));cv2.imwrite('cw.jpg',np.vstack(I));b.close()
