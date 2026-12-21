from t1 import *
D=1/10
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;n=[0]
    def shot(): g.screenshot(path='vf/b/%05d.jpg'%n[0],type='jpeg',quality=85);n[0]+=1
    ev("$('sheet').hidden=true;GD=null;J.askedSpark=1;S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0");ev("scene4(true);0");g.wait_for_function("CUT&&CUT.len>20",timeout=120000);ev("endFilm();0")
    ev("(()=>{const U=upRoad(),p=onLine(U,10);car.x=p.x;car.z=p.z;car.yaw=p.yaw;car.v=15;settle(1);camNow=null;Y.t=57.9;const r=render;render=()=>{};let n=0;while(n++<3000&&!(RAM.on&&RAM.r<28))tick(.033,performance.now()/1000);render=r})()")
    # last seconds of the road block, portal, tunnel, brake
    for i in range(int(30/D)):
        ev(f"(()=>{{if(CUT&&CUT.brk&&CUT.t>1.2&&!window.BK)window.BK=1,CUT.brk();tick({D},performance.now()/1000)}})()");shot()
        if ev("!!(CUT&&CUT.len==16)"):break
    g.wait_for_function("CUT&&CUT.len==16",timeout=60000)
    while ev("!!(CUT&&CUT.len==16)"):
        ev(f"tick({D},performance.now()/1000)");shot()
    b.close()
