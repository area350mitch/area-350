from t1 import *
with sync_playwright() as p:
    b,g=page(p,300,300);ev=g.evaluate;g.wait_for_function("SU&&TK");ev("$('sheet').hidden=true;GD=null;S.foot=true;S.sit=true;{const s=local(SEAT);Object.assign(guy,{x:s[0],z:s[2],y:s[1],yaw:car.yaw,v:0})};0")
    for a in ("null","[.2,.35,-1.25]","[.2,.35,-.8]","[.2,.35,-.4]","[.2,.0,-.8]","[.2,.8,-.4]","[.4,.6,0]","[0,.4,.3]"):
        print(a,ev("""a=>{SU.force=[0,0,0,1];SU.w=[0,0,0,1];SU.mod=a?O=>arm(O,'R',...a):null;SU.at=null;suitPose(performance.now());const T=foreT(),c=Math.cos(car.yaw),s=Math.sin(car.yaw),L=q=>{const x=q[0]+cx()-car.x,z=q[2]+cz()-car.z;return[c*x+s*z,q[1]-car.y,-s*x+c*z].map(v=>+v.toFixed(2))};return JSON.stringify([L(M.pt(T,[0,0,0])),L(M.pt(T,[.42,0,0])),L(M.pt(meT(),jnt(SU.M,17,[0,1.65,0]))),L(M.pt(meT(),jnt(SU.M,22,[.85,1.36,.1])))])}""",json.loads(a.replace('[.','[0.').replace(',.',',0.').replace('-.','-0.'))))
    b.close()
