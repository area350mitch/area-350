from t1 import *
import cv2
# the same moments, old and new: crash, orb, grab, sneak, chase, portal
out=sys.argv[1];W,H=(390,760);only=sys.argv[2] if len(sys.argv)>2 else 'all'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport=dict(width=W,height=H),device_scale_factor=1.6);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("if(!localStorage['a350co.spot'])localStorage['a350co.spot']='%s',localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',e,flush=True));g.goto('http://127.0.0.1:%d/index.html'%PORT);g.wait_for_function('S.ready&&SU',timeout=110000);ev=g.evaluate
    ev("S.stop=true;Math.random=(()=>{let s=7;return()=>{s=(s*16807)%2147483647;return s/2147483647}})();$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;animals=()=>{};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];document.head.insertAdjacentHTML('beforeend','<style>#skip{display:none!important}</style>');0")
    def to(t):ev("t=>{const r=render;render=()=>{};while(CUT&&CUT.t<t-.1)tick(.05,performance.now()/1000);render=r;tick(.05,performance.now()/1000);tick(.05,performance.now()/1000)}",t)
    def sh(n):g.screenshot(path=f'/home/claude/mk/ab/{out}_{n}.png');print(n,ev("gl.getError()"),flush=True)
    os.makedirs('/home/claude/mk/ab',exist_ok=True)
    ev('scene2()');g.wait_for_function("CUT",timeout=90000);time.sleep(.5)
    for n,t in(('a_boom',5.0),('b_orb',9),('c_up',19.2),('d_kneel',23)):to(t);sh(n)
    ev("(()=>{const r=render;render=()=>{};while(CUT&&Y.k=='land')tick(.05,performance.now()/1000);ORB.v=[0,0,0];grabFilm();render=r})()")
    for n,t in(('e_hold',2.6),('f_chest',6.7),('g_arm',10.4),('h_show',17)):to(t);sh(n)
    ev("(()=>{const r=render;render=()=>{};while(CUT)tick(.05,performance.now()/1000);render=r})()");g.wait_for_function("Y&&Y.k=='sneak'",timeout=60000)
    ev("(()=>{const q=at4(Y.C,-9,-7);guy.x=q[0];guy.z=q[1];guy.y=world.land(...q);S.look=Math.atan2(Y.C.z-q[1],Y.C.x-q[0])+.25;guy.yaw=S.look;camNow=null;Y.det=0;for(let i=0;i<6;i++)tick(.03,performance.now()/1000)})()");sh('i_sneak')
    ev("scene4()");g.wait_for_function("CUT",timeout=60000);time.sleep(.5)
    for n,t in(('j_swat',2.4),('k_front',5.2),('l_heli',12.6)):to(t);sh(n)
    ev("(()=>{const r=render;render=()=>{};endFilm();const q=Y.C.road;toRoad(q[0],q[1],car.yaw);car.v=14;Y.trail=[];Y.ut=0;Y.uGo=0;Y.t=30;for(let i=0;i<50;i++){car.v=12;tick(.033,performance.now()/1000)}render=r;tick(.03,1);for(const u of Y.sus.slice(0,2)){const c=Math.cos(car.yaw),s=Math.sin(car.yaw);u.x=car.x+c*9-s*(u.i?3:-3.2);u.z=car.z+s*9+c*(u.i?3:-3.2);u.yaw=car.yaw+.2;u.y=world.ground(u.x,u.z)}wBlast(car.x+Math.cos(car.yaw)*14,world.ground(car.x+Math.cos(car.yaw)*14,car.z+Math.sin(car.yaw)*14),car.z+Math.sin(car.yaw)*14,.9);tick(.1,performance.now()/1000);tick(.1,performance.now()/1000)})()");sh('m_chase')
    ev("portalFilm()")
    for n,t in(('n_wheel',5.2),('o_portal',11.2)):to(t);sh(n)
    b.close()
