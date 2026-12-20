from t1 import *
import subprocess,cv2,numpy as np
part=sys.argv[1];dry=len(sys.argv)>2;FP=20;W,H=390,780;src=open('rec4.py').read()
boot=src[src.index('ev("""window.W2=')+6:src.index('"""',src.index('ev("""window.W2=')+10)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=1 if dry else 1.4);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True));g.goto('http://127.0.0.1:%d/index.html'%PORT);g.wait_for_function('S.ready',timeout=110000);g.evaluate('S.stop=true');g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};mibT=slideT=copW=ckT=1e9;for(let i=0;i<90;i++)blend(.1);S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];document.head.insertAdjacentHTML('beforeend','<style>#skip,#sskip{display:none!important}</style>');0")
    ev(open('bot.js').read());ev(boot)
    ev("(()=>{const g0=goOut;goOut=async(...a)=>{BTR.out_=1;return g0(...a)}})()")
    # a clock that moves with the film, and a list of every sound
    ev("""window.SIM_=performance.now();performance.now=()=>window.SIM_;window.LOG_=[];window.FTM_=0;window.RPL_=false;
    for(const k of['zap','boom','noiseHit','tone','thud','thunder']){const f=eval(k);const w=(...a)=>{if(window.RPL_)return f(...a);LOG_.push([FTM_,k,a])};eval(k+'=w')}
    SND.play=(k,t0,v=1)=>{LOG_.push([FTM_,'snd',[k,Math.max(0,CUT.t-t0),v,Math.max(0,t0-CUT.t)]])};SND.stop=()=>LOG_.push([FTM_,'stop',[]]);SND.load=()=>{};
    const S0=STPP;window.OT=0;window.ND=0;window.TQ_=[];window.TC_=0;window.LS_=Date.now();window.PUMP_=d=>{TC_+=d;for(const q of[...TQ_])if(q.t<=TC_){const i=TQ_.indexOf(q);if(i>=0)TQ_.splice(i,1);try{q.f(...q.a)}catch(e){}}};setInterval(()=>{if(Date.now()-LS_>1500)PUMP_(.2)},200);const ST0=setTimeout;window.setTimeout=(f,ms=0,...a)=>{if(typeof f!='function')return ST0(f,ms,...a);const q={f,a,t:TC_+ms/1000};TQ_.push(q);return q};const CT0=clearTimeout;window.clearTimeout=q=>{const i=TQ_.indexOf(q);if(i>=0)TQ_.splice(i,1);else CT0(q)};window.STPP=d=>{SIM_+=d*1000;FTM_+=d;LS_=Date.now();PUMP_(d);if(!CUT&&Y&&Y.k=='orb'){const a=Math.atan2(ORB.z-guy.z,ORB.x-guy.x);S.look+=wrapA(a-S.look)*.3;inp.y=-1;inp.x=0;inp.run=1;tick(d,performance.now()/1000);return 'orb'}
      if(!CUT&&R_&&R_.base){if(guy.x<-20.2){openBunker();return 'open'}S.look+=wrapA(Math.atan2(-guy.z,-22-guy.x)-S.look)*.2;inp.y=-1;inp.x=0;inp.run=0;tick(d,performance.now()/1000);return 'bunker'}if(R_&&CUT){inp.y=0;if(CUT.brk&&CUT.t>1&&!window.BK_){BK_=1;CUT.brk()}tick(d,performance.now()/1000);return 'film'}if(!CUT&&!Y&&!HOOK.realm&&BTR.out_){inp.y=inp.x=0;if(!S.ready)return 'wait';window.HM_=(window.HM_||0)+d;if(HM_>2.2&&HM_<5.2){inp.y=-1;S.look+=d*.35}else if(HM_>5.2)S.look+=d*.5;$('sheet').hidden=true;tick(d,performance.now()/1000);return HM_>9.5?'end':'home'}if(!CUT&&Y&&Y.k=='chase'&&RAM.on){inp.gas=1;tick(d,performance.now()/1000);return 'ram'}if(!CUT&&Y&&Y.k=='chase'){DR();{const r=world.nearestRoad(car.x,car.z),p=r&&r.L.pts[r.i];if(p){const w=-(car.x-p[0])*p[4]+(car.z-p[1])*p[3];if(Math.abs(w)>r.L.half*.7){const k=(Math.abs(w)-r.L.half*.7)*.12*Math.sign(w);car.x+=p[4]*k;car.z-=p[3]*k}if(car.v<3&&Y.t>4){window.STK=(window.STK||0)+d;if(STK>.8){STK=0;const v=15;toRoad(car.x,car.z,car.yaw);car.v=v}}else window.STK=0;if(car.v>15)inp.gas=0}}Y.hp=Math.max(Y.hp,38);Y.box=0;if(Y.t>9&&Y.t<29)Y.t=29.5;if(Y.t>46&&Y.t<57)Y.t=58;tick(d,performance.now()/1000);return 'chase'}return S0(d)};0""")
    start={'A':'scene1()','B':'scene2()','C':'scene4(true)'}[part];ev(start+";0");g.wait_for_function("X1||CUT",timeout=90000);time.sleep(1.5)
    if dry:ev("window.RR=render;window.SW=n=>{render=n?RR:()=>{}};SW(0)")
    out=f'/home/claude/mk/n6{part}.mp4';I=[]
    ff=None if dry else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FP),'-i','-','-vf','scale=546:1092','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','veryfast',out],stdin=subprocess.PIPE);n=0;t0=time.time();w=0;seen=[]
    while n<4200:
        if dry and n%50==0:ev("SW(1)")
        s=ev("d=>STPP(d)",1/FP)
        if not seen or s!=seen[-1]:seen.append(s);print(n,s,round(n/FP,1),flush=True)
        if part=="A" and n%260==0:ev("COCK.on=!COCK.on")
        if part=='A' and not ev("!!X1"):break
        if part=='B' and ev("Y&&Y.k=='gov'"):break
        if part=='C' and s=='end':break
        if s=='wait':
            w+=1;time.sleep(.1)
            if w>300:print('STUCK');break
            continue
        w=0
        if dry:
            if n%50==0:g.screenshot(path='r5_.png');I.append(cv2.resize(cv2.imread('r5_.png'),(170,340),interpolation=3));ev("SW(0)")
        else:ff.stdin.write(g.screenshot(type='jpeg',quality=88))
        n+=1
        if n%240==0:print(n,s,round(time.time()-t0),ev("gl.getError()"),flush=True)
    if dry:
        while len(I)%10:I.append(I[0]*0)
        cv2.imwrite(f'r6{part}.jpg',np.vstack([np.hstack(I[i:i+10]) for i in range(0,len(I),10)]))
    else:
        ff.stdin.close();ff.wait()
    r=ev("""async T=>{const C=new OfflineAudioContext(2,Math.ceil((T+3)*44100),44100),out=C.createGain();out.gain.value=.5;out.connect(C.destination);RPL_=true;const keep=au;let at=0,cur=null;const A={get currentTime(){return at},sampleRate:44100,destination:C.destination};for(const k of['createOscillator','createGain','createBiquadFilter','createBuffer','createWaveShaper','createDynamicsCompressor','createStereoPanner','createDelay','createConvolver'])A[k]=(...a)=>C[k](...a);A.createBufferSource=()=>{const n=C.createBufferSource(),s=n.start.bind(n);n.start=(w=0,...a)=>s(Math.max(w,at),...a);return n};au={A,out};S.sound=true;const bad={};for(const[t,k,a]of LOG_){at=t;try{if(k=='stop'){if(cur){cur.g.gain.setValueAtTime(cur.v,t);cur.g.gain.linearRampToValueAtTime(0,t+.3);cur=null}}else if(k=='snd'){const b=await C.decodeAudioData(await(await fetch(a[0]+'.mp3')).arrayBuffer()),s=C.createBufferSource(),g=C.createGain();s.buffer=b;g.gain.setValueAtTime(a[2]*2,0);s.connect(g).connect(out);s.start(t+a[3],a[1]);cur={g,v:a[2]*2}}else eval(k)(...a)}catch(e){bad[k]=String(e)}}au=keep;const B=await C.startRendering(),L=B.getChannelData(0),R=B.getChannelData(1),o=new Int16Array(L.length*2);let pk=0;for(let i=0;i<L.length;i++)pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i]));for(let i=0;i<L.length;i++){o[i*2]=Math.tanh(L[i]*1.1)*32000;o[i*2+1]=Math.tanh(R[i]*1.1)*32000}window.PCM=new Uint8Array(o.buffer);return[LOG_.length,pk,bad,PCM.length]}""",n/FP);print('SOUND',r,flush=True)
    if not dry:
        with open(f'/home/claude/mk/n6{part}.pcm','wb') as f:
            import base64
            for i in range(0,r[3],3000000):f.write(base64.b64decode(ev("([i,n])=>{let s='';const q=PCM.subarray(i,i+n);for(let k=0;k<q.length;k+=8192)s+=String.fromCharCode(...q.subarray(k,k+8192));return btoa(s)}",[i,3000000])))
    print('DONE',n,seen,flush=True);b.close()
