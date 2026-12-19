from t1 import *
import cv2,numpy as np
ks=[int(x) for x in sys.argv[1].split(',')];ts=[float(x) for x in sys.argv[2].split(',')];W,H=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (560,620)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=1.5);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True));g.on('console',lambda m:print('C',m.text[:400]) if 'GL' in m.text or 'ERROR' in m.text else 0);g.goto('http://127.0.0.1:%d/index.html'%PORT);g.wait_for_function('S.ready&&SU',timeout=110000);ev=g.evaluate
    ev("S.stop=true;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];document.head.insertAdjacentHTML('beforeend','<style>#skip,#cap,#cine,#snk,#toast{display:none!important}</style>');0")
    ev("scene4(true)");g.wait_for_function("CUT",timeout=90000);time.sleep(1)
    ev("(()=>{const r=render;render=()=>{};endFilm();for(let i=0;i<110;i++){const R=world.nearestRoad(car.x,car.z),P=R.L.pts,f=Math.cos(car.yaw)*P[R.i][3]+Math.sin(car.yaw)*P[R.i][4]>0?1:-1;let j=R.i,d=0;while(j+f>0&&j+f<P.length-1&&d<14){d+=Math.hypot(P[j+f][0]-P[j][0],P[j+f][1]-P[j][1]);j+=f}const a=Math.atan2(P[j][1]-car.z,P[j][0]-car.x);inp.x=clampN(wrapA(a-car.yaw)*2,-1,1);inp.gas=car.v<12?1:0;tick(1/30,1);Y.box=0;Y.hp=90}Y.ufo=[];render=r})()")
    ev("window.S9=JSON.stringify([car.x,car.y,car.z,car.yaw]);0");n=0
    ev("""(()=>{CUT=null;Y.k='chase';Y.ufo=[];Y.sus=[];Y.hes=[];Y.t=0;GAUNT.g=1;window.MODE_='';
     const a0=car.yaw,L=q=>onTruck(q);film({len:1e9,X:car.x,Z:car.z,clear:12,dof:0,on(){const s=car.yaw;lampAt([car.x+Math.cos(s+1)*9,car.y+6,car.z+Math.sin(s+1)*9],[-Math.cos(s+1),-.55,-Math.sin(s+1)],.07)},cam(){const g=car.yaw+(MODE_=='b'?2.35:.95),r=MODE_=='b'?13:12.5;const x=car.x+Math.cos(g)*r,z=car.z+Math.sin(g)*r;return MODE_=='b'?[[x-cx(),Math.max(world.land(x,z)+1.2,car.y+2.3),z-cz()],[Math.cos(car.yaw)*9,car.y+4.2,Math.sin(car.yaw)*9],.98]:[[x-cx(),Math.max(world.land(x,z)+1.2,car.y+2.5),z-cz()],[0,car.y+1.6,0],.80]},glow(Q,t){if(MODE_=='s')drawShield(Q,KK_,.50,[2.6,.8,2.0]);if(MODE_=='b'){const a=L([1.6,2.1,-1.3].map((v,i)=>i==2?1.35:v)),b=V.add(a,[Math.cos(car.yaw+.10)*31,11.5,Math.sin(car.yaw+.10)*31]);BLASTS[KK_](Q,a,b,KK_==4?.60:KK_==3||KK_==5?1:KK_==6?.80:.74,t);Q.flush();gl.depthMask(true);gl.enable(gl.DEPTH_TEST);Q.ready();Q.ship('wasp',TT(V.add(b,[0,.3,0]),car.yaw+2.4,0,.3,1.7),{hit:.15,rim:[.05,.05,.08],piece:flap(t)});gl.depthMask(false)}},end(){}})})()""")
    for k in ks:
        ev("k=>{window.KK_=Math.abs(k);MODE_=k<0?'b':'s';const r3=Math.random;for(let i=0;i<4;i++)tick(.03,20.3+i*.03)}",k)
        g.screenshot(path=f'gt_{k}_0.png');print(k,ev("gl.getError()"),flush=True)
    b.close()
I=[[cv2.resize(cv2.imread(f'gt_{k}_{t:g}.png'),(W*400//H,400),interpolation=3) for t in ts] for k in ks]
F=[x for r in I for x in r];n=4 if len(F)>3 else len(F)
while len(F)%n:F.append(F[0]*0)
cv2.imwrite('gt.jpg',np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]))
