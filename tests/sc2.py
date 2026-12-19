import sys
from t1 import *
W,H=int(sys.argv[1]),int(sys.argv[2]);mode=sys.argv[3]
with sync_playwright() as p:
    b,g=page(p,W,H);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};animals=()=>{};CRASH.lon=-105.3475;CRASH.lat=39.6465;S.gx=1;window.REN=render;render=()=>{}")
    if mode=='film':
        ev("scene2()");g.wait_for_function("CUT||window.BAD",timeout=90000);ev("S.stop=true");ev(SETTLE)if 0 else 0
        for t in [float(x) for x in sys.argv[4:]]:
            ev(f"while(CUT&&CUT.t<{t}-.11)tick(.05,performance.now()/1000);render=REN;tick(.05,performance.now()/1000);tick(.05,performance.now()/1000);render=()=>{{}}");g.screenshot(path=f'/home/claude/cotest/s1_{mode}_{t:g}.png');print(t,ev("[gl.getError(),CUT&&CUT.t,$('cap').textContent]"),flush=True)
        print(ev("JSON.stringify([Y.C,Y.b,Y.k])"))
    if mode=='sneak':
        ev("window.LG=[];{const f0=fetch;window.fetch=(u,...a)=>{if(String(u).includes('NaN')){LG.push(new Error().stack);return Promise.reject(1)}return f0(u,...a)}}{const s0=world.stream;}window.CKN=n=>{if(!isFinite(guy.x+guy.z)&&!LG.length){LG.push(n,JSON.stringify(Y&&{cr:Y.cr,h:Y.hide[0],C:Y.C}),JSON.stringify(guy),JSON.stringify(inp),S.look);guy.x=0;guy.z=0}};for(const [i,f] of HOOK.tick.entries())HOOK.tick[i]=(a,b)=>{f(a,b);CKN('tick'+i+f.toString().slice(0,80))};{const w=walk;walk=d=>{w(d);CKN('walk')}}")
        ev("scene3()");g.wait_for_function("Y&&Y.k=='sneak'",timeout=90000);ev("S.stop=true")
        print(ev("JSON.stringify([Y.C,[guy.x,guy.z],inCamp(Y.C,guy.x,guy.z),nearTruck()])"))
        shot=lambda n:(ev("render=REN;tick(.02,performance.now()/1000);tick(.02,performance.now()/1000);render=()=>{}"),g.screenshot(path=f'/home/claude/cotest/s1_{mode}_{n}.png'),print(n,ev("[Y.k,+Y.t.toFixed(1),+Y.det.toFixed(2),Y.st,+Y.dogT.toFixed(2),inCamp(Y.C,guy.x,guy.z).map(v=>+v.toFixed(1)),Y.m&&inCamp(Y.C,Y.m.x,Y.m.z).map(v=>+v.toFixed(1)),$('toast').textContent,action()&&action()[0],gl.getError()]"),flush=True))
        ev("window.rrn=(s,f)=>{for(let i=0;i<s*30&&Y;i++){f&&f();tick(1/30,performance.now()/1000)}};window.wgo=(x,z,v=1)=>()=>{const p=at4(Y.C,x,z),a=Math.atan2(p[1]-guy.z,p[0]-guy.x);const d=Math.hypot(p[0]-guy.x,p[1]-guy.z);S.look=a;inp.x=0;inp.y=d<.6?0:-v}")
        ev("rrn(1)");shot('1')
        ev("rrn(8.5)");shot('2')
        g.locator('#scr').dispatch_event('pointerdown');print('crouch',ev("Y.cr"));ev('rrn(.3,wgo(-12,-6))');print(ev('LG'),flush=True)
        print(ev("(()=>{const f=wgo(-12,-6);for(let i=0;i<180;i++){const b=[guy.x,guy.z,guy.v];f();tick(1/30,performance.now()/1000);if(!isFinite(guy.x+guy.z+guy.v+guy.y))return JSON.stringify([i,b,guy,inp,S.look])}return 'ok'})()"));shot('3')
        g.locator('#srk').dispatch_event('pointerdown');ev("rrn(.4)");ev("rrn(2)");shot('4')
        print('walls',ev("world.wallAt(guy.x,guy.z,1)"))
        ev("{const p=at4(Y.C,1.3,-2.6);guy.x=p[0];guy.z=p[1];Y.det=0;Y.st='fire';Y.stT=9;const q=at4(Y.C,-2.4,8.4);Y.m.x=q[0];Y.m.z=q[1]}rrn(.3)");shot('5')
        g.click('#door');ev("rrn(2.5)");shot('6')
        ev("rrn(4.2)");shot('7');g.locator('#skey').dispatch_event('pointerdown');time.sleep(1.5);ev("rrn(.2)");print(ev("Y&&Y.k"),ev("!$('sfail').hidden"))
        ev("rrn(3,()=>{inp.gas=1})");shot('8')
        ev("Y.k='sneak';Y.det=.99;Y.st='round';S.foot=true;{const q=[guy.x=Y.m.x+3,guy.z=Y.m.z]};Y.cr=false;rrn(1)");print(ev("Y.k"));time.sleep(1.2);g.screenshot(path='/home/claude/cotest/s1_sneak_9.png')
    b.close()
