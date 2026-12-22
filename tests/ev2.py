from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;I=[]
    errs=[];g.on('pageerror',lambda e:errs.append(str(e)[:300]))
    def shot(): ev("$('sheet').hidden=true;$('memory').hidden=true");g.screenshot(path='ev_.png');I.append(cv2.imread('ev_.png'))
    def T(n): ev(f"for(let i=0;i<{n};i++)tick(.05,1)")
    def A(): return ev("R_&&R_.action()&&R_.action()[0]")
    def DO(): ev("R_.action()[1]()")
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:3,rdP:1};J.parts=[];S.gx=1;clockOf=()=>Date.parse('2026-12-20T05:30:00Z');skyTick();CRW.load();0");g.wait_for_timeout(1500)
    for k in range(30):
        if ev("(()=>{for(let i=0;i<10&&!RDR.f;i++)tick(.1,1);return !!RDR.f})()"): break
        g.wait_for_timeout(2000)
    print('k',k,errs[:3])
    ev("(()=>{const f=RDR.f,p=facAt(f,[-19.2,0]);S.foot=true;Object.assign(guy,{x:p[0],z:p[1],y:world.land(p[0],p[1])});camNow=null;})()");T(5)
    print('out',ev("[$('goalT').textContent, (()=>{for(const h of HOOK.action){const r=h();if(r)return r[0]}})()]"))
    ev("enterEvid()");T(10);shot();print('in',A(),ev("$('goalT').textContent"))
    ev("Object.assign(guy,{x:-31,z:0});");T(3);print(A());DO()
    import time;t0=time.time();print(ev("(()=>{let n=0;while(CUT&&CUT.t<2.3&&n<200){tick(.05,1);n++}return [n,CUT&&CUT.t]})()"),time.time()-t0);shot();ev("(()=>{while(CUT)tick(.05,1)})()")
    ev("Object.assign(guy,{x:-20,z:-.3});");T(3);print(A());DO();T(10);print(ev("$('goalT').textContent"))
    ev("Object.assign(guy,{x:2,z:.5,yaw:0});S.look=0;");T(10);shot()
    ev("Object.assign(guy,{x:6,z:0});");T(2);print(A());DO();T(50);print(A(),ev("$('goalT').textContent"));DO();T(6);shot()
    ev("(()=>{for(let i=0;i<400&&BRK.plug;i++){tick(.05,1);if(BRK.plug&&BRK.plug.s)R_.action()[1]()}})()");print('cut',ev('!!CUT'))
    ev("(()=>{while(CUT&&CUT.t<4)tick(.05,1)})()");shot();ev("(()=>{while(CUT)tick(.05,1)})()")
    ev("Object.assign(guy,{x:12,z:-2,yaw:0});S.look=0;");T(10);shot()
    ev("Object.assign(guy,{x:21,z:-3.5});");T(2);print(A());DO();T(2);print(A());DO()
    ev("Object.assign(guy,{x:13.6,z:5.2});");T(2);print(A());DO()
    ev("Object.assign(guy,{x:15,z:1.5});");T(2);print(A());DO()
    for t in [4,9.5]:
        ev(f"(()=>{{while(CUT&&CUT.t<{t})tick(.05,1)}})()");shot()
    ev("(()=>{while(CUT)tick(.05,1)})()");T(10);shot();print(ev("[J.act,J.parts]"))
    ev("leaveRealm()");T(10);print('after',ev("[RDR.alarm,$('goalT').textContent]"))
    ev("RDR.alarm=0;J.act.rd=5;enterRealm(baseRoom());Object.assign(guy,{x:23,z:1.6});S.look=0;");T(10);print(ev("R_.action()&&R_.action()[0]"));shot()
    print(errs[:5])
    cv2.imwrite('ev.jpg',cv2.resize(np.hstack(I),None,fx=.4,fy=.4));b.close()
