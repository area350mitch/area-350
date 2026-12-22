from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1};J.parts=['barrel','scope','battery'];0");g.wait_for_timeout(1500)
    ev("enterRealm(baseRoom());Object.assign(guy,{x:BENCH.x,z:BENCH.z+1.6,yaw:-1.57});S.look=-1.57;for(let i=0;i<10;i++)tick(.05,1)")
    print(ev("[guy.x,guy.z,!!CUT,R_.base,typeof R_.action, String(R_.action).slice(0,120)]"))
    b.close()
