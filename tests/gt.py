from t1 import *
import cv2,numpy as np
ks=[int(x) for x in sys.argv[1].split(',')];ts=[float(x) for x in sys.argv[2].split(',')];W,H=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (560,620)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=1.5);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True));g.on('console',lambda m:print('C',m.text[:400]) if 'GL' in m.text or 'ERROR' in m.text else 0);g.goto('http://127.0.0.1:%d/index.html'%PORT);g.wait_for_function('S.ready&&SU',timeout=110000);ev=g.evaluate
    ev("S.stop=true;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];document.head.insertAdjacentHTML('beforeend','<style>#skip,#cap,#cine{display:none!important}</style>');0")
    ev("scene4(true)");g.wait_for_function("CUT",timeout=90000);time.sleep(1)
    ev("(()=>{const r=render;render=()=>{};endFilm();for(let i=0;i<110;i++){const R=world.nearestRoad(car.x,car.z),P=R.L.pts,f=Math.cos(car.yaw)*P[R.i][3]+Math.sin(car.yaw)*P[R.i][4]>0?1:-1;let j=R.i,d=0;while(j+f>0&&j+f<P.length-1&&d<14){d+=Math.hypot(P[j+f][0]-P[j][0],P[j+f][1]-P[j][1]);j+=f}const a=Math.atan2(P[j][1]-car.z,P[j][0]-car.x);inp.x=clampN(wrapA(a-car.yaw)*2,-1,1);inp.gas=car.v<12?1:0;tick(1/30,1);Y.box=0;Y.hp=90}Y.ufo=[];render=r})()")
    ev("window.S9=JSON.stringify([car.x,car.y,car.z,car.yaw]);0");n=0
    for k in ks:
        ev("k=>{CUT=null;const q=JSON.parse(S9);Object.assign(car,{x:q[0],y:q[1],z:q[2],yaw:q[3],v:0});settle(1);Y.k='chase';Y.po=null;GT.k=k;portalFilm()}",k)
        for t in ts:
            ev("t=>{const r=render;render=()=>{};while(CUT&&CUT.t<t-.1)tick(.05,performance.now()/1000);render=r;tick(.05,performance.now()/1000);tick(.05,performance.now()/1000)}",t);ev("(()=>{const o=Y.po,n=[Math.cos(o.a),0,Math.sin(o.a)],u=[-n[2],0,n[0]];o.o=1;Y.run=1;const on=CUT.on;CUT.on=()=>{};car.x=o.x-n[0]*8.0-u[0]*6.2;car.z=o.z-n[2]*8.0-u[2]*6.2;car.yaw=o.a+.45;car.y=world.ground(car.x,car.z);settle(1);settle(1);CUT.X=o.x-n[0]*6;CUT.Z=o.z-n[2]*6;CUT.clear=15;Y.hes=[];const L=[o.x-n[0]*6,o.y+3.2,o.z-n[2]*6];lampAt(L,[-n[0]*.6,-1,-n[2]*.6],.16);CUT.cam=()=>{const x=o.x-n[0]*17.5+u[0]*4.2,z=o.z-n[2]*17.5+u[2]*4.2;return[[x-cx(),Math.max(world.land(x,z)+1.5,o.y-1.2),z-cz()],[o.x-cx()-u[0]*2.6,o.y+.1,o.z-cz()-u[2]*2.6],.92]};for(let i=0;i<4;i++)tick(.033,performance.now()/1000);CUT.on=on})()") if os.environ.get('SHOW') else 0;g.screenshot(path=f'gt_{k}_{t:g}.png');print(k,t,ev("gl.getError()"),flush=True)
    b.close()
I=[[cv2.resize(cv2.imread(f'gt_{k}_{t:g}.png'),(W*400//H,400),interpolation=3) for t in ts] for k in ks]
F=[x for r in I for x in r];n=4 if len(F)>3 else len(F)
while len(F)%n:F.append(F[0]*0)
cv2.imwrite('gt.jpg',np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]))
