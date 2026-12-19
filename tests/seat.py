from t1 import *
with sync_playwright() as p:
    b,g=page(p,700,700);ev=g.evaluate;g.wait_for_function("SU&&TK");ev("$('sheet').hidden=true;GD=null;J.askedSpark=1;S.gx=1;0")
    ev("loadShip('wasp');0")
    import cv2,numpy as np;I=[]
    for cam in ([[1.9,2.3,-.2],[.9,1.9,0]],[[1.55,2.05,.55],[1.5,1.7,-.4]],[[1.0,2.05,.6],[1.75,1.5,-.5]],[[3.4,2.3,.3],[1.3,1.7,-.3]]):
        ev("""c=>{window.QC=c;if(CUT)CUT=null;const L=q=>{const p=local(q);return[p[0]-cx(),p[1],p[2]-cz()]};film({len:99,X:car.x,Z:car.z,clear:9,on(){S.foot=true;S.sit=true;const s=local(SEAT);Object.assign(guy,{x:s[0],z:s[2],y:s[1],yaw:car.yaw,v:0});SU.force=[0,0,0,1];SU.w=[0,0,0,1];SU.mod=O=>arm(O,'R',.2,.35,-1.25);GAUNT.g=1;GAUNT.orb=1},cam(){return[L(QC[0]),L(QC[1]),.9]},end(){}})}""",cam)
        ev("tick(.03,1);tick(.03,1);tick(.03,1)");g.screenshot(path='s_.png');I.append(cv2.resize(cv2.imread('s_.png'),(450,450),interpolation=3))
    cv2.imwrite('seat.jpg',np.hstack(I));b.close()
