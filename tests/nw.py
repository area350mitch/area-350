# nw.py what times...   stills of each new piece
from t1 import *
import cv2,numpy as np
what=sys.argv[1]; W,H=(390,844) if 'p' in sys.argv[2:3] else (844,390)
SETUP="$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0"
STEP="([t,k])=>{const r=render,rr=realmRender;render=()=>{};realmRender=()=>{};let n=0;const c=CUT;while((k?CUT===c&&CUT.t<t-.06:WT<t)&&n++<4000){WT+=.05;tick(.05,performance.now()/1000)}render=r;realmRender=rr;if(SUA.k){SUA.fade=0;SUA.keep=0}tick(.03,performance.now()/1000);tick(.03,performance.now()/1000);return [CUT?CUT.t:null,Y&&Y.k,gl.getError()]}"
def shots(g,ts,film=1):
    I=[]
    for t in ts:
        r=g.evaluate(STEP,[t,film]);g.screenshot(path=what+'_.png');im=cv2.imread(what+'_.png');cv2.putText(im,str(t),(8,24),0,.7,(255,255,255),2);I.append(im);print(t,r)
    return I
def save(I,n=3):
    while len(I)%n:I.append(I[0]*0)
    cv2.imwrite('nw_%s.jpg'%what,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
with sync_playwright() as p:
    b,g=page(p,W,H);ev=g.evaluate;g.wait_for_function("SU&&MOV.c");ev(SETUP);ev("window.WT=0;CRW.load()");ts=[float(x) for x in sys.argv[3:]]
    if what=='land':
        ev("(()=>{scene3=()=>{window.S3=1};})()");ev("scene2();0");g.wait_for_function("CUT&&Y&&Y.C",timeout=90000);ev("CUT=null;SND.stop&&SND.stop();Y.k='grab';guy.x=Y.C.x+30;guy.z=Y.C.z-10;guy.y=world.land(guy.x,guy.z);walkFilm();0");g.wait_for_function("CUT&&CUT.len>18&&CUT.len<18.5",timeout=60000);save(shots(g,ts))
    if what=='crash':
        ev("scene2();0");g.wait_for_function("CUT&&Y&&Y.C",timeout=90000);save(shots(g,ts))
    if what=='end':
        ev("scene4(true);0");g.wait_for_function("CUT&&CUT.len>20",timeout=120000);ev("endFilm();0");ev("(()=>{for(let i=0;i<30;i++)tick(.05,performance.now()/1000)})()");print(ev("[Y&&Y.k,car.v]"));ev("(()=>{const U=upRoad(),p=onLine(U,10);car.x=p.x;car.z=p.z;car.yaw=p.yaw;car.v=15;settle(1);camNow=null})()");ev("Y.t=57.9;0");print("road",ev("roadFar(roadLine(car.x,car.z,car.yaw,380))"));I=[]
        for d in ts:
            r=ev("d=>{const r=render;render=()=>{};let n=0;while(!CUT&&!(RAM.on&&RAM.r<d)&&n++<1500)tick(.033,performance.now()/1000);render=r;camNow=null;if(!CUT){tick(.02,performance.now()/1000);tick(.02,performance.now()/1000)}return [n,RAM.r,car.v,SLOW,Y&&Y.k,!!CUT,gl.getError()]}",d);print(d,r);g.screenshot(path=what+'_.png');I.append(cv2.imread(what+'_.png'))
        save(I)
    if what=='queen':
        ev("scene4(true);0");g.wait_for_function("CUT&&CUT.len>20",timeout=120000);ev("endFilm();0");ev("(()=>{const U=upRoad(),p=onLine(U,10);car.x=p.x;car.z=p.z;car.yaw=p.yaw;car.v=15;settle(1);camNow=null;Y.t=57.9;const r=render;render=()=>{};let n=0;while(n++<3000&&!(CUT&&CUT.brk))tick(.033,performance.now()/1000);render=r})()");print(ev("[!!CUT,R_&&1,RAM.B&&1]"));ev("endFilm();0");g.wait_for_function("CUT&&CUT.len==16",timeout=60000);I=shots(g,ts);ev("endFilm();0");print(ev("[!!CUT,CUT&&CUT.len,R_&&1,BTR.night,BTR.x,QN.hide]"));I+=shots(g,[3,8]);save(I)
    if what=='rack':
        ev("J.act={base:1};baseRoom();enterRealm(baseRoom());0");ev("Object.assign(guy,{x:21.5,z:1});S.look=0;S.tilt=.1;for(let i=0;i<10;i++)tick(.05,1)");print(ev("R_.action()&&R_.action()[0]"));g.screenshot(path='x_.png');I=[cv2.imread('x_.png')];ev("R_.action()[1]()");g.screenshot(path='x_.png');I.append(cv2.imread('x_.png'));save(I,2)
    if what=='bunk':
        ev("baseRoom();BTR.night=1;enterRealm(baseRoom());brakeFilm();0");I=shots(g,[.2,1.0,2.0,3.2,5.0]);g.evaluate("endFilm();0");I+=shots(g,ts);print(ev("[!!CUT,CUT&&CUT.len]"))
        ev("CUT&&endFilm();0");print(ev("(()=>{for(let i=0;i<10;i++)tick(.05,1);guy.x=-20.5;guy.z=0;tick(.02,1);return R_.action()[0]})()"));g.screenshot(path='x_.png');I.append(cv2.imread('x_.png'));ev("openBunker();0");I+=shots(g,[1.5,3.0,4.2]);ev("endFilm();0");g.wait_for_function("S.ready&&!HOOK.realm&&CUT",timeout=90000);g.wait_for_timeout(1500);I+=shots(g,[.6,2,3.2,4.5,6]);ev('endFilm();0');ev("(()=>{for(let i=0;i<30;i++)tick(.05,performance.now()/1000)})()");ev("$('sheet').hidden=true");print(ev("[BX.no,BX.x,BX.z,BX.bad,guy.x,guy.z,gl.getError()]"));g.screenshot(path='x_.png');I.append(cv2.imread('x_.png'));ev("S.look+=Math.PI;camNow=null;tick(.02,1);tick(.02,1)");g.screenshot(path='x_.png');I.append(cv2.imread('x_.png'));save(I)
    b.close()
