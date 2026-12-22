from t1 import *
import time
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:6,gun:1,smile1:1,p3:3,legs:2,p4:1};0");g.wait_for_timeout(1500)
    t0=time.time();print(ev("(()=>{const t=performance.now();const r=lakePlace();return [!!r,performance.now()-t]})()"),time.time()-t0)
    t0=time.time();ev("for(let i=0;i<5;i++)tick(.05,1)");print('5 ticks',time.time()-t0)
    b.close()
