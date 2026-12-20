from t1 import *
import cv2,numpy as np
with sync_playwright() as p:
    I=[]
    b,g=page(p,390,844);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.askedSpark=1;S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0");ev("scene4(true);0");g.wait_for_function("CUT&&CUT.len>20",timeout=120000);ev("endFilm();0");ev("(()=>{const U=upRoad(),p=onLine(U,10);car.x=p.x;car.z=p.z;car.yaw=p.yaw;car.v=15;settle(1);camNow=null;for(let i=0;i<30;i++)tick(.05,performance.now()/1000)})()")
    for q in ["0","S.gx=0;level(0)","S.gx=2;level(2)","S.gx=1;level(1);Y.he&&(Y.hes=[])"]:
        ev(q+";tick(.02,1);tick(.02,1)");g.screenshot(path='st_.png');I.append(cv2.imread('st_.png')[200:700])
    cv2.imwrite('st%s.jpg'%sys.argv[1],np.hstack(I));b.close()
