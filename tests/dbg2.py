from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1,gun:1};J.parts=['barrel'];0");g.wait_for_timeout(1500)
    ev("enterRealm(baseRoom());Object.assign(guy,{x:LANE.x,z:LANE.z,yaw:Math.PI});S.look=Math.PI;S.tilt=0;for(let i=0;i<10;i++)tick(.05,1)")
    print(ev("[GN.drawn,!!GN.tg,S.foot,!!CUT,GN.down,GN.ammo]"))
    ev("GN.aimOn=true;for(let i=0;i<10;i++)tick(.05,1)")
    for i in range(3):
        print(ev(f"(()=>{{const t=GN.tg[0];const dx=t.x-guy.x,dz=t.z-guy.z,dy=t.y-(guy.y+1.68);S.look=Math.atan2(dz,dx);const p=Math.atan2(dy,Math.hypot(dx,dz));S.tilt=(.08-p)/.9;const a=[S.look,S.tilt];for(let i=0;i<3;i++)tick(.05,1);const d=GN.dir();return [a,[S.look,S.tilt],d,[dx,dy,dz],GN.cool,GN.rel,GN.down,GN.drawn]}})()"))
        ev("gFire(false)");print(ev("[GN.shots,GN.tg[0].n,GN.fx.length&&GN.fx[0].b]"))
        ev("for(let i=0;i<60;i++)tick(.05,1)")
    b.close()
