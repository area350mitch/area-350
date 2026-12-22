from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;I=[];errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]))
    def shot(): ev("$('sheet').hidden=true;$('memory').hidden=true");g.screenshot(path='mn_.png');I.append(cv2.imread('mn_.png'))
    def T(n,d=.05): ev(f"for(let i=0;i<{n};i++)tick({d},1)")
    def walk(x,z,n=200):
        for i in range(n//10):
            r=ev(f"(()=>{{for(let i=0;i<10;i++){{const dx={x}-guy.x,dz={z}-guy.z;if(Math.hypot(dx,dz)<.6){{keys.w=0;return 1}}const h=Math.atan2(dz,dx);guy.yaw=h;S.look=h;keys.w=1;tick(.05,1)}}keys.w=0;return 0}})()")
            if r: break
        ev("keys.w=0")
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1,gun:1,rngDone:1,gFirst:1,gHits:10,smile1:1,p3:1};J.parts=['barrel'];0");g.wait_for_timeout(1500)
    ev("enterRealm(goldMine());S.look=0");T(10);shot()
    print(ev("[guy.x,guy.z,R_.solid(guy.x,guy.z,.45),GN.drawn]"))
    walk(12,0);T(2);shot()
    print('crawl',ev("CRW2.map(c=>c.st).join(',')"))
    ev("GN.aimOn=true");T(10)
    for k in range(6):
        ev("(()=>{const c=CRW2.filter(c=>!c.dead).sort((a,b)=>Math.hypot(a.x-guy.x,a.z-guy.z)-Math.hypot(b.x-guy.x,b.z-guy.z))[0];if(!c)return;const y=(c.st==='ceil'?c.y-.3:c.y+.35);const dx=c.x-guy.x,dz=c.z-guy.z,dy=y-(guy.y+1.68);S.look=Math.atan2(dz,dx);S.tilt=(.08-Math.atan2(dy,Math.hypot(dx,dz)))/.9})()");T(3);ev("gFire(false)");T(6)
        if k==1: shot()
    print('after',ev("[CRW2.filter(c=>c.dead).length, CRH.hp, CRW2.slice(0,3).map(c=>c.st+':'+c.hp)]"))
    ev("GN.aimOn=false");walk(14,-1.2);print(ev("R_.action()&&R_.action()[0]"));ev("R_.action()&&R_.action()[1]()")
    ev("(()=>{while(CUT&&CUT.t<3.5)tick(.05,1)})()");shot();ev("(()=>{while(CUT)tick(.05,1)})()")
    print('gold',ev("[J.gold,J.act.goldK]"))
    ev("CRW2.forEach(c=>c.dead=1);Object.assign(guy,{x:98,z:-4})");T(5);ev("Object.assign(guy,{x:112,z:-4})");T(10);shot()
    ev("Object.assign(guy,{x:MLEG[0].x-Math.cos(MLEG[0].a)*2.2,z:MLEG[0].z-Math.sin(MLEG[0].a)*2.2})");T(3);print(ev("R_.action()&&R_.action()[0]"));ev("R_.action()[1]()")
    ev("(()=>{while(CUT&&CUT.t<2)tick(.05,1)})()");shot();ev("(()=>{while(CUT)tick(.05,1)})()");T(30);shot()
    print('wave',ev("CRW2.filter(c=>!c.dead).length"),ev("CRH.hp"))
    ev("CRW2.forEach(c=>c.dead=1);Object.assign(guy,{x:MLEG[1].x-Math.cos(MLEG[1].a)*2.2,z:MLEG[1].z-Math.sin(MLEG[1].a)*2.2})");T(3);print(ev("R_.action()&&R_.action()[0]"));ev("R_.action()[1]()");ev("(()=>{while(CUT)tick(.05,1)})()")
    ev("CRH.hp=10;CRW2.push({x:guy.x+.5,z:guy.z,y:0,st:'run',hp:2,t:0,yaw:0,atk:0,dead:0,i:99,home:[guy.x,guy.z]})");T(40);print('down',ev("[CRH.hp,guy.x,guy.z]"))
    ev("leaveRealm()");T(10);print(ev("[J.act.p3,J.act.legs,$('goalT').textContent]"))
    ev("enterRealm(baseRoom());Object.assign(guy,{x:2,z:4,yaw:0});S.look=0");T(40);shot();print(ev("[J.act.p3,$('goalT').textContent]"))
    print(errs[:5])
    cv2.imwrite('mn.jpg',cv2.resize(np.hstack(I),None,fx=.33,fy=.33));b.close()
