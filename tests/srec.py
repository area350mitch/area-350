from t1 import *
import subprocess,time
FP=20;W,H=390,780;R=1.6
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=R);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True));g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate('S.stop=true');g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};clockOf=()=>Date.parse('2026-12-19T00:10:00Z');skyTick();WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;for(let i=0;i<90;i++)blend(.1);S.gx=1")
    ev("scene1()");g.wait_for_function("X1",timeout=60000);time.sleep(2);ev("white(0)")
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FP),'-i','-','-vf','scale=624:1248','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','fast','-movflags','+faststart','/home/claude/mk/Scene 1 video.mp4'],stdin=subprocess.PIPE)
    n=0;t0=time.time();dt=1/FP
    while True:
        s=ev("""d=>{if(!X1){if(!CUT)return 'x';tick(d,performance.now()/1000);window.CT=CUT;return 'l'}const x=X1,k=S1P[x.p];if(k=='fight'){if(x.t>25&&!x.foes.length){s1Next();return 'f'}x.in.fire=x.t>1.6?1:0;$('sfire').classList.toggle('on',!!x.in.fire);const b=x.foes.filter(f=>f.p[0]>6).sort((a,b)=>a.p[0]-b.p[0])[0];let gx=0,gy=0;if(b){gx=(b.p[2]*.8-x.s[0])*.3;gy=(b.p[1]*.7-x.s[1])*.3}for(const r of x.rocks)if(r.p[0]>0&&r.p[0]<26){const z=x.s[0]-r.p[2],y=x.s[1]-r.p[1];if(Math.hypot(z,y)<r.s+3){gx+=Math.sign(z||1)*1.2;gy+=Math.sign(y||1)*.5}}inp.x+=(clampN(gx,-1,1)-inp.x)*.25;inp.y+=(clampN(-gy,-1,1)-inp.y)*.25;x.in.clk=x.t>11&&x.t<11.3?1:0;if(x.clk>0)x.in.fire=0;$('pad').firstElementChild.style.transform=`translate(${inp.x*42}px,${inp.y*42}px)`}
        if(k=='fall'){if(x.t<.1)x.t=.1;const r=x.rings.filter(r=>r.p[1]<-1).sort((a,b)=>b.p[1]-a.p[1])[0];let gx=0,gy=0;if(r){gx=(r.p[0]-x.s[0])*.6;gy=(-r.p[2]-x.s[1])*.6}for(const j of x.junk)if(j.p[1]>-30&&j.p[1]<1){const z=x.s[0]-j.p[0],y=x.s[1]+j.p[2];if(Math.hypot(z,y)<1.7){gx+=Math.sign(z||1)*1.5;gy+=Math.sign(y||1)*.6}}inp.x+=(clampN(gx,-1,1)-inp.x)*.25;inp.y+=(clampN(-gy,-1,1)-inp.y)*.25;$('pad').firstElementChild.style.transform=`translate(${inp.x*42}px,${inp.y*42}px)`;if(x.t>7&&!x.jmp){x.jmp=1;x.t=14}}
        s1Tick(d,0);return k}""",dt)
        if s=='x':break
        ff.stdin.write(g.screenshot(type='jpeg',quality=88));n+=1
        if n%100==0:print(n,s,round(time.time()-t0),flush=True)
    ff.stdin.close();ff.wait();print('DONE',n);b.close()
