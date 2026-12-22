from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:3};J.parts=[];0")
    ev("enterEvid();BRK.fan=1;BRK.pow=1;BRK.left=60;BRK.open=1;Object.assign(guy,{x:6,z:0});for(let i=0;i<3;i++)tick(.05,1)")
    for q in [(11,1.5),(20.8,-3.6)]:
        for i in range(80):
            ev(f"(()=>{{const dx={q[0]}-guy.x,dz={q[1]}-guy.z;const h=Math.atan2(dz,dx);guy.yaw=h;S.look=h;keys.w=Math.hypot(dx,dz)>.5?1:0}})();tick(.1,0)")
        print(ev("[guy.x,guy.z,R_.action()&&R_.action()[0]]"))
    b.close()
