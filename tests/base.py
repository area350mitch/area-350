from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;T="for(let i=0;i<12;i++)tick(.05,performance.now()/1000);"
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,s1:1};J.cash=77;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];saveJ();0");x=ev("[car.x,car.z,J.cash]")
    ev("enterRealm(baseRoom());"+T);print(ev("[!!R_,$('leave').textContent]"));g.screenshot(path='bs1.png');ev("$('leave').onclick()");print(ev("$('sheet').innerText"));g.click('text=Go back to where I was');ev(T);print(x,ev("[!!R_,car.x,car.z,J.cash,S.foot]"))
    ev("enterRealm(baseRoom());"+T);ev("$('leave').onclick()");g.click('text=Drive out at my place');ev("(()=>{let n=0;while(CUT&&n++<200)tick(.05,performance.now()/1000)})()");g.wait_for_function("S.ready&&!R_&&CUT",timeout=90000);ev("endFilm();"+T);print(ev("[!!R_,J.cash,S.foot,BX.no,NIGHT,DAWN,clockNow(),FX.lock]"))
    ev("S.foot=true;Object.assign(guy,{x:BX.x+Math.cos(BX.yaw)*3,z:BX.z+Math.sin(BX.yaw)*3});guy.y=world.ground(guy.x,guy.z);"+T);print(ev("(a=>a&&a[0])(action())"));g.screenshot(path='bs2.png')
    ev("S.foot=false;S.stop=false;0");g.wait_for_timeout(4000);print(ev("[S.ready,gl.getError()]"));b.close()
