from t1 import *
with sync_playwright() as p:
    b,g=page(p,330,330);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;S.foot=true;0");print(ev("()=>{poseOn(STAND);SU.w=[1,0,0,0];suitPose(performance.now());return JSON.stringify([legSets(),[...SU.v.slice(0,9)],[...SU.M.slice(0,12)],SU.xf,S.eyes,S.inside,S.cam])}")[:900]);b.close()
