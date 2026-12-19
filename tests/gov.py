from t1 import *
import sys
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};animals=()=>{};CRASH.lon=-105.3475;CRASH.lat=39.6465;S.gx=1;window.REN=render;render=()=>{}")
    ev("scene3()");g.wait_for_function("Y&&Y.k=='sneak'",timeout=90000);ev("S.stop=true")
    ev("Y.cr=true;HOOK.cam=()=>lookCam([Math.cos(guy.yaw+1.3)*3,guy.y+1.2,Math.sin(guy.yaw+1.3)*3],[0,guy.y+.7,0],.8);for(let i=0;i<20;i++)tick(1/30,performance.now()/1000);window.CH=HOOK.tick.length;HOOK.tick.push(()=>{if(window.ZQ)lampAt([guy.x+Math.cos(guy.yaw+1)*4,guy.y+2.5,guy.z+Math.sin(guy.yaw+1)*4],[-Math.cos(guy.yaw+1),-.4,-Math.sin(guy.yaw+1)],.5)});window.ZQ=1;render=REN;tick(.02,1);tick(.02,1);window.ZQ=0");g.screenshot(path='s1_gov_cr.png');ev("HOOK.cam=null;render=()=>{};Y.k='';y0(false);scene4(true)");g.wait_for_function("CUT",timeout=60000)
    snap=lambda n:(ev("render=REN;tick(.02,performance.now()/1000);tick(.02,performance.now()/1000);render=()=>{}"),g.screenshot(path=f's1_gov_{n}.png'))
    for t in(1.5,4.9,7.4,10):ev(f"while(CUT&&CUT.t<{t})tick(.05,performance.now()/1000)");snap(t);print("=",t,ev("$('cap').textContent"),flush=True)
    ev("while(CUT)tick(.05,performance.now()/1000)");print("=",ev("[Y.k,car.x,car.z]"))
    ev("""window.DR=()=>{const r=world.nearestRoad(car.x,car.z);if(!r)return;const P=r.L.pts,f=Math.cos(car.yaw)*P[r.i][3]+Math.sin(car.yaw)*P[r.i][4]>0?1:-1;let i=r.i,d=0;while(i+f>0&&i+f<P.length-1&&d<14){d+=Math.hypot(P[i+f][0]-P[i][0],P[i+f][1]-P[i][1]);i+=f}const a=Math.atan2(P[i][1]-car.z,P[i][0]-car.x);inp.x=clampN(wrapA(a-car.yaw)*2.2,-1,1);if(window.FGT)for(const u of Y.sus){const c=Math.cos(car.yaw),s=Math.sin(car.yaw),lx=(u.x-car.x)*c+(u.z-car.z)*s,lz=-(u.x-car.x)*s+(u.z-car.z)*c;if(Math.abs(lx)<4.5&&Math.abs(lz)<3&&!(u.spin>0)){inp.x=Math.sign(lz)*.8;break}}inp.gas=car.v<(Math.abs(wrapA(a-car.yaw))>.35?8:18)?1:0;inp.brake=car.v>20?1:0}""")
    for n in(4,9,20,40):
        ev(f"while(Y&&Y.k=='chase'&&Y.t<{n}){{DR();tick(1/30,performance.now()/1000)}}");snap(f'c{n}');print("=",n,ev("Y&&[Y.k,+Y.t.toFixed(1),Y.hp|0,+Y.box.toFixed(2),+car.v.toFixed(1),Y.mi|0,Y.sus.map(s=>Math.hypot(s.x-car.x,s.z-car.z)|0).join(),gl.getError()]"),flush=True)
    ev("while(Y&&Y.k=='chase'){DR();tick(1/30,performance.now()/1000)}");print("=",ev("Y&&[Y.k,+Y.t.toFixed(1),Y.hp|0,Y.box]"))
    if ev("Y.k")!='hide':ev("Y.k='chase';hideFilm()")
    for t in(2.2,6,10):ev(f"while(CUT&&CUT.t<{t})tick(.05,performance.now()/1000)");snap(f'h{t}')
    ev("while(CUT)tick(.05,performance.now()/1000)");print("=",ev("[Y,NIGHT,$('sheetT').textContent,JSON.stringify(J.act),document.body.className]"))
    b.close()
