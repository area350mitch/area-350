from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;I=[]
    def shot(): ev("$('sheet').hidden=true;$('memory').hidden=true");g.screenshot(path='ev_.png');I.append(cv2.imread('ev_.png'))
    def T(n): ev(f"for(let i=0;i<{n};i++)tick(.05,1)")
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:3,rdP:1};J.parts=[];S.gx=1;0");g.wait_for_timeout(2000)
    ev("enterEvid()");g.wait_for_timeout(500);ev("Object.assign(guy,{x:-34,z:0});S.look=0");T(20);shot()
    ev("Object.assign(guy,{x:-31,z:0});");T(3);ev("R_.action()[1]()");ev("(()=>{while(CUT&&CUT.t<1.0)tick(.05,1)})()");shot();ev("(()=>{while(CUT&&CUT.t<2.1)tick(.05,1)})()");shot();ev("(()=>{while(CUT)tick(.05,1)})()")
    print(ev("[$('white').style.opacity, FX.night]"))
    ev("BRK.pow=1;BRK.left=99;Object.assign(guy,{x:6,z:0});");T(2);ev("R_.action()[1]()");T(30);shot()
    ev("BRK.plug=null;BRK.open=1;Object.assign(guy,{x:12,z:2.5,yaw:-.3});S.look=-.3");T(10);shot()
    cv2.imwrite('ev3.jpg',cv2.resize(np.hstack(I),None,fx=.45,fy=.45));b.close()
