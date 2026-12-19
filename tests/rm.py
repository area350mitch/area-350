from t1 import *
import subprocess
FP=30;W,H=390,780
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=1.6);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True));g.goto('http://127.0.0.1:%d/index.html'%PORT);g.wait_for_function('S.ready&&SU',timeout=110000);ev=g.evaluate
    ev("S.stop=true;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];document.head.insertAdjacentHTML('beforeend','<style>#skip{display:none!important}</style>');0")
    ev('scene2()');g.wait_for_function("CUT",timeout=90000);time.sleep(.5)
    ev("(()=>{const r=render;render=()=>{};while(CUT&&Y.k=='land')tick(.05,performance.now()/1000);ORB.v=[0,0,0];grabFilm();while(CUT.t<1.6)tick(.033,1);render=r})()")
    for nm,end in(('fwd',17.6),('back',7.1)):
        if nm=='back':ev("CUT=null;STONES.l=[];morphBack()")
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FP),'-i','-','-vf','scale=624:1248','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','medium','/home/claude/mk/mo_%s.mp4'%nm],stdin=subprocess.PIPE);n=0;t0=time.time()
        while ev("()=>CUT?CUT.t:99")<end:
            ev("d=>tick(d,performance.now()/1000)",1/FP);ff.stdin.write(g.screenshot(type='jpeg',quality=90));n+=1
            if n%60==0:print(nm,n,round(time.time()-t0),flush=True)
        ff.stdin.close();ff.wait();print('DONE',nm,n,flush=True)
    b.close()
