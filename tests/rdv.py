from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;I=[]
    def shot(): ev("$('sheet').hidden=true");g.screenshot(path='rd_.png');I.append(cv2.imread('rd_.png'))
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1};S.gx=1;clockOf=()=>Date.parse('2026-12-20T05:30:00Z');skyTick();CRW.load();0");g.wait_for_timeout(1500)
    for k in range(30):
        r=ev("(()=>{for(let i=0;i<10&&!RDR.f;i++)tick(.1,1);return !!RDR.f})()")
        if r: break
        g.wait_for_timeout(2000)
    ev("(()=>{const f=RDR.f,p=facAt(f,[60,0]);S.foot=true;Object.assign(guy,{x:p[0],z:p[1],y:world.land(p[0],p[1])});camNow=null;for(let i=0;i<20;i++)tick(.05,1)})()")
    g.wait_for_timeout(3000)
    for q in [[38,8,5],[30,-22,9],[-34,6,6]]:
        ev(f"(()=>{{const f=RDR.f,e=facAt(f,[{q[0]},{q[1]}]),d=facAt(f,[0,0]);const ey=world.land(e[0],e[1])+{q[2]},dy=world.land(d[0],d[1])+3;film({{len:3,cam:t=>[[e[0]-cx(),ey,e[1]-cz()],[d[0]-cx(),dy,d[1]-cz()],.95]}});for(let i=0;i<10;i++)tick(.05,1)}})()")
        g.wait_for_timeout(1500);ev("for(let i=0;i<3;i++)tick(.05,1)");shot();ev("CUT&&(CUT.t=99);tick(.05,1)")
    ev("J.act.rd=2;J.act.rdV=1;enterRealm(baseRoom());Object.assign(guy,{x:21,z:-.5});for(let i=0;i<5;i++)tick(.05,1)");ev("planFilm();0")
    for t in [3,8,12]:
        ev(f"(()=>{{while(CUT&&CUT.t<{t})tick(.05,1)}})()");shot()
    cv2.imwrite('rdv.jpg',cv2.resize(np.hstack(I),None,fx=.5,fy=.5));b.close()
