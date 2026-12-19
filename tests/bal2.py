from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};animals=()=>{};CRASH.lon=-105.3475;CRASH.lat=39.6465;S.gx=1;window.REN=render;render=()=>{}")
    ev("scene3()");g.wait_for_function("Y&&Y.k=='sneak'",timeout=90000);ev("S.stop=true;missionFailed=()=>{};window.W=(p,v)=>{let i=0;return()=>{const q=p[Math.min(i,p.length-1)],w=at4(Y.C,q[0],q[1]),a=Math.atan2(w[1]-guy.z,w[0]-guy.x),d=Math.hypot(w[0]-guy.x,w[1]-guy.z);if(d<.8&&i<p.length-1)i++;S.look=a;inp.y=d<.5?0:-v;inp.x=0}}")
    JS="""(wait)=>{for(let i=0;i<3300;i++){if(i>30*wait)F();else inp.x=inp.y=0;tick(1/30,performance.now()/1000);if(Y.k=='caught')return 'caught '+Y.t.toFixed(0)+' '+Y.st+' '+inCamp(Y.C,guy.x,guy.z).map(v=>v.toFixed(0));const a=action();if(a&&a[0])return 'DOOR '+Y.t.toFixed(0)+' det '+Y.det.toFixed(2)}return 'time'}"""
    for nm,cr,wait in(('stand rush',0,0),('crouch at once',1,0),('crouch wait 10',1,10),('crouch wait 25',1,25),('crouch wait 40',1,40)):
        r=[]
        for k in range(4):
            ev("Y.b=null;FX.lock=false;Y.nS=0;scene3()");time.sleep(.1);ev(f"Y.cr={'true' if cr else 'false'};window.F=W([[-16,-7],[-6,-6.2],[1.4,-2.3]],1)");r.append(ev(JS,wait))
        print(nm,r,flush=True)
    ev("Y.b=null;FX.lock=false;scene3()");time.sleep(1);ev("Y.cr=true;for(let i=0;i<30;i++)tick(1/30,performance.now()/1000);HOOK.cam=()=>lookCam([Math.cos(guy.yaw+1.3)*3,guy.y+1.2,Math.sin(guy.yaw+1.3)*3],[0,guy.y+.7,0],.8);sneakTick=()=>{};lampAt([guy.x+Math.cos(guy.yaw+1)*4,guy.y+2.5,guy.z+Math.sin(guy.yaw+1)*4],[-Math.cos(guy.yaw+1),-.4,-Math.sin(guy.yaw+1)],.5);SU.mod=crouch;SU.xf=M.move(0,-.34,0);render=REN;guy.v=0;for(let i=0;i<3;i++)tick(.02,1)");g.screenshot(path='/home/claude/cotest/cr.png')
    b.close()
