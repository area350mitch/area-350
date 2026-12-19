from t1 import *
import subprocess,sys
FP=15;W,H=390,780;part=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=1.6);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True));g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate('S.stop=true');g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};animals=()=>{};mibT=slideT=copW=ckT=1e9;for(let i=0;i<90;i++)blend(.1);S.gx=1;CRASH.lon=-105.3475;CRASH.lat=39.6465;0")
    ev(open('bot.js').read())
    ev("""window.W2=(p)=>{let i=0;return()=>{const q=p[Math.min(i,p.length-1)],w=at4(Y.C,q[0],q[1]),a=Math.atan2(w[1]-guy.z,w[0]-guy.x),d=Math.hypot(w[0]-guy.x,w[1]-guy.z);if(d<.8&&i<p.length-1)i++;S.look+=wrapA(a-S.look)*.12;inp.y=d<.5?0:-1;inp.x=0;$('pad').firstElementChild.style.transform=`translate(0px,${inp.y*42}px)`}};
    window.DR=()=>{const r=world.nearestRoad(car.x,car.z);if(!r)return;const P=r.L.pts,f=Math.cos(car.yaw)*P[r.i][3]+Math.sin(car.yaw)*P[r.i][4]>0?1:-1;let i=r.i,d=0;while(i+f>0&&i+f<P.length-1&&d<14){d+=Math.hypot(P[i+f][0]-P[i][0],P[i+f][1]-P[i][1]);i+=f}const a=Math.atan2(P[i][1]-car.z,P[i][0]-car.x);let w=clampN(wrapA(a-car.yaw)*2.2,-1,1);if(Y.sus)for(const u of Y.sus){const c=Math.cos(car.yaw),s=Math.sin(car.yaw),lx=(u.x-car.x)*c+(u.z-car.z)*s,lz=-(u.x-car.x)*s+(u.z-car.z)*c;if(Math.abs(lx)<4.5&&Math.abs(lz)<3&&!(u.spin>0)&&(Y.t>6&&Y.t<8.5||Y.t>17&&Y.t<19)){w=Math.sign(lz)*.55;break}}inp.x+=(w-inp.x)*.4;inp.gas=car.v<(Math.abs(wrapA(a-car.yaw))>.35?8:17)?1:0;inp.brake=car.v>20?1:0};
    window.STPP=d=>{if(X1){const x=X1,k=S1P[x.p];if(k=='fight'){x.s||0;BOT(.9);x.hp=Math.max(x.hp,x.t<30?55:20);if(x.t>12&&x.t<12.1)x.t=36;$('sfire').classList.toggle('on',!!x.in.fire);$('pad').firstElementChild.style.transform=`translate(${inp.x*42}px,${inp.y*42}px)`;if(x.t>52&&x.t<60)x.t=79}s1Tick(d,performance.now()/1000);return k}
      if(CUT){const n=CUT;tick(d,performance.now()/1000);return 'film'}if(!Y||!Y.k)return 'wait';const k=Y.k;if(k=='sneak'){if(!window.ZPA){Y.st='round';Y.wp=1;Y.wT=0;Y.dir=1;window.ZPA=W2([[-16,-7],[-9.5,-8.6],[-6,-6.2],[1.4,-2.3]]);const q=at4(Y.C,-20,-10);guy.x=q[0];guy.z=q[1]}if(Y.t>1&&!Y.cr)$('scr').dispatchEvent(new PointerEvent('pointerdown'));if(Y.t>2.2&&!(window.ZTH)){window.ZTH=1;S.look=Math.atan2(at4(Y.C,-22,12)[1]-guy.z,at4(Y.C,-22,12)[0]-guy.x)}if(Y.t>2.8&&window.ZTH==1){window.ZTH=2;$('srk').dispatchEvent(new PointerEvent('pointerdown'))}if(Y.t>4.4)window.ZPA();else inp.x=inp.y=0;Y.det=Math.min(Y.det,.8);const a=action();if(a&&a[0]){window.ZAT=(window.ZAT||0)+d;inp.y=0;if(ZAT>1)a[1]()}}
      else if(k=='key'){inp.x=inp.y=0;if(Y.glow>=1&&!Y.crank&&(window.ZKT=(window.ZKT||0)+d)>.5)$('skey').dispatchEvent(new PointerEvent('pointerdown'))}
      else if(k=='flee'){const a=Math.atan2(Y.C.road[1]-car.z,Y.C.road[0]-car.x);if(Y.t<4&&Math.hypot(Y.C.road[0]-car.x,Y.C.road[1]-car.z)>7){inp.x=clampN(wrapA(a-car.yaw)*2,-1,1);inp.gas=1}else DR();if(Y.t>13)Y.t=46}
      else if(k=='chase'){DR();Y.hp=Math.max(Y.hp,30);Y.box=0;if(Y.t>26&&Y.t<70)Y.t=78}tick(d,performance.now()/1000);return k};0""")
    start={'A':'scene1()','B':'scene2()','C':'scene4(true)'}[part];ev(start);g.wait_for_function("X1||CUT",timeout=90000);time.sleep(1.5)
    out=f'/home/claude/mk/part{part}.mp4';ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FP),'-i','-','-vf','scale=624:1248','-c:v','libx264','-pix_fmt','yuv420p','-crf','23','-preset','fast','-movflags','+faststart',out],stdin=subprocess.PIPE);n=0;t0=time.time();w=0;seen=[]
    while n<2600:
        s=ev("d=>STPP(d)",1/FP)
        if s not in seen:seen.append(s);print(n,s,flush=True)
        if part=='A' and not ev("!!X1"):break
        if part=='B' and ev("Y&&Y.k=='gov'"):break
        if part=='C' and ev("!Y"):break
        if s=='wait':
            w+=1;time.sleep(.1)
            if w>300:print('STUCK');break
            continue
        ff.stdin.write(g.screenshot(type='jpeg',quality=86));n+=1
        if n%150==0:print(n,s,round(time.time()-t0),flush=True)
    ff.stdin.close();ff.wait();print('DONE',n,flush=True);b.close()
