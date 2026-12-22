from t1 import *
import time,sys
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:6,gun:1,smile1:1,p3:3,legs:2,p4:"+sys.argv[1]+",news:1,crane:1};0");g.wait_for_timeout(1500)
    for i in range(3):
        t0=time.time();print(ev("(()=>{try{tick(.05,1)}catch(e){return e.stack.slice(0,400)}})()"));print('tick',time.time()-t0,flush=True)
    b.close()
