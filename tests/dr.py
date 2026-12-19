from t1 import *
import subprocess
with sync_playwright() as p:
    b,g=page(p,412,860);ev=g.evaluate;ev("$('sheet').hidden=true;GD=null;J.askedSpark=1;J.tours={asked:1,engine:1,time:1};animals=()=>{};clockOf=()=>Date.parse('2026-06-20T18:30-06:00');WX.kind='clear';S.gx=1;skyTick();for(let i=0;i<90;i++)blend(.1);Object.assign(car,{x:-560,z:-23,yaw:0,v:0});car.y=world.ground(car.x,car.z);settle(1);camNow=null;0");ev(SETTLE)
    ff=subprocess.Popen('ffmpeg -y -loglevel error -f image2pipe -c:v mjpeg -r 20 -i - -c:v libx264 -crf 24 -pix_fmt yuv420p drive.mp4'.split(),stdin=subprocess.PIPE)
    ev("window.DT=0;window.DS=()=>{DT+=.05;const t=DT;inp.gas=1;inp.brake=0;inp.x=0;const L={z:-23};if(t<9.5){inp.x=clampN((-22.6-car.z)*.12-wrapA(car.yaw)*2.2,-1,1)}else if(t<11.6){inp.x=1;inp.brake=t<10.1?.5:0;inp.gas=t<10.1?0:1}else{const r=world.nearestRoad(car.x,car.z);const P=r.L.pts,f=Math.cos(car.yaw)*P[r.i][3]+Math.sin(car.yaw)*P[r.i][4]>0?1:-1,q=P[Math.max(0,Math.min(P.length-1,r.i+f*2))],a=Math.atan2(q[1]-car.z,q[0]-car.x);inp.x=clampN(wrapA(a-car.yaw)*2,-1,1);inp.gas=.6}tick(.05,performance.now()/1000);return [t.toFixed(2),(car.v*2.237).toFixed(0),car.vy.toFixed(2),(car.smoke||0).toFixed(2),car.x|0,car.z|0].join(' ')}")
    for i in range(280):
        r=ev("DS()");i%20==0 and print(r,flush=True);ff.stdin.write(g.screenshot(type='jpeg',quality=85))
    ff.stdin.close();ff.wait();b.close()
