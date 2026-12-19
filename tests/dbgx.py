from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;g.wait_for_function("SU")
    ev("$('memory').hidden=true;$('sheet').hidden=true;window.SY=[];{const s=say;say=(...a)=>{SY.push(a[0]);s(...a)}};shrink()");
    for i in range(8):
        ev("for(let i=0;i<20;i++)tick(.05,performance.now()/1000)");g.wait_for_timeout(300);print(ev("JSON.stringify([!!HOOK.realm,CUT&&CUT.t,SY,S.foot,typeof R_!='undefined'&&!!R_])"))
    b.close()
