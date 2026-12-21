from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1};loadPeople();0");g.wait_for_function("PP",timeout=60000)
    ev("(()=>{const U=upRoad(),p=onLine(U,10);car.x=p.x;car.z=p.z;car.yaw=p.yaw;car.v=14;settle(1);camNow=null;CMP.wait=0;Math.random=()=>.1})()")
    print(ev("(()=>{for(let i=0;i<40&&!CMP.m;i++){car.v=14;tick(.05,1)}return !!CMP.m})()"))
    for k in range(3):
        print(ev("(()=>{const r=render;render=()=>{};for(let i=0;i<50;i++){inp.gas=1;tick(.05,1)}render=r;tick(.02,1);return CMP.m?[CMP.st,Math.round(Math.hypot(car.x-CMP.m.x,car.z-CMP.m.z)),$('toast').innerText]:'gone'})()"))
        g.screenshot(path=f'cmp{k}.png')
    b.close()
