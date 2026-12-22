import sys,os,time
from t1 import *
seg=sys.argv[1];D=.1;out=f'vb/{seg}';os.makedirs(out,exist_ok=True)
for f in os.listdir(out): os.remove(f'{out}/{f}')
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;n=[0]
    g.add_style_tag(content='#white{display:none!important}')
    def shot(): ev("$('memory').hidden=true");g.screenshot(path=f'{out}/%05d.jpg'%n[0],type='jpeg',quality=85);n[0]+=1
    def run(sec,js=''):
        for i in range(int(sec/D)):
            if js: ev(js)
            ev(f"tick({D},1)");shot()
    def walkto(x,z,maxs=12,js=''):
        for i in range(int(maxs/D)):
            r=ev(f"(()=>{{const dx={x}-guy.x,dz={z}-guy.z;if(Math.hypot(dx,dz)<.5){{keys.w=0;return 1}}const h=Math.atan2(dz,dx);guy.yaw=h;S.look=h;keys.w=1;return 0}})()")
            if js: ev(js)
            ev(f"tick({D},1)");shot()
            if r: break
        ev("keys.w=0")
    def act(): return ev("(R_?R_.action():(()=>{for(const h of HOOK.action){const r=h();if(r)return r}})())?.[0]")
    def doact(): ev("(R_?R_.action():(()=>{for(const h of HOOK.action){const r=h();if(r)return r}})())[1]()")
    def film(js=''):
        while ev("!!CUT"):
            if js: ev(js)
            ev(f"tick({D},1)");shot()
    ev("setInterval=()=>0;$('sheet').hidden=true;J.askedSpark=1;J.tours={asked:1,engine:1,time:1};S.gx=1;clockOf=()=>Date.parse('2026-12-20T05:30:00Z');skyTick();CRW.load();0")
    ev("J.act={base:1,clue1:1,rd:3,rdP:1,fac:{la:39.63975,lo:-105.32003,yaw:1.902}};J.parts=[];0");g.wait_for_timeout(1500)
    if seg=='a':
        for k in range(20):
            if ev("(()=>{for(let i=0;i<10&&!RDR.f;i++)tick(.1,1);return !!RDR.f})()"): break
            g.wait_for_timeout(1500)
        ev("(()=>{const f=RDR.f,p=facAt(f,[-30,26]);S.foot=true;Object.assign(guy,{x:p[0],z:p[1],y:world.land(p[0],p[1])});camNow=null;})()")
        ev(SETTLE);ev("for(let i=0;i<20;i++)tick(.05,1)")
        pts=ev("[[-30,8],[-24,2],[-19.2,0]].map(q=>facAt(RDR.f,q))")
        for q in pts: walkto(q[0],q[1],8)
        print('act',act());run(.8);doact();run(4)
        walkto(-31.6,0,8);print(act());doact();film();run(1)
    if seg=='b':
        ev("enterEvid();BRK.fan=1;Object.assign(guy,{x:-23,z:0,yaw:Math.PI/2});S.look=Math.PI/2");ev("for(let i=0;i<5;i++)tick(.05,1)")
        walkto(-20,-.3,5);print(act());doact();run(2.5)
        walkto(-8,0,10);walkto(5.8,0,10);print(act());run(.5);doact()
        for i in range(260):
            ev(f"tick({D},1)");shot()
            s=ev("BRK.plug?BRK.plug.s:-1")
            if s>0 and s<.55: doact()
            if not ev("!!BRK.plug"): break
        film();run(1)
    if seg=='c':
        ev("enterEvid();BRK.fan=1;BRK.pow=1;BRK.left=60;BRK.open=1;Object.assign(guy,{x:6,z:0,yaw:Math.PI/2});S.look=Math.PI/2");ev("for(let i=0;i<5;i++)tick(.05,1)")
        walkto(11,1.5,6);walkto(20.8,-3.6,8);doact();run(2);doact();run(2)
        walkto(13.6,5.2,8);doact();run(1.2);walkto(15,1.5,6);print(act());doact();film();run(2)
        walkto(-8,0,10);walkto(-38,0,16)
    if seg=='d':
        ev("J.act.rd=4;J.act.orb2=1;J.act.pc2=1;J.parts=['scope','barrel'];0")
        for k in range(20):
            if ev("(()=>{for(let i=0;i<10&&!RDR.f;i++)tick(.1,1);return !!RDR.f})()"): break
            g.wait_for_timeout(1500)
        ev("(()=>{const f=RDR.f,p=facAt(f,[-19.2,0]);S.foot=true;Object.assign(guy,{x:p[0],z:p[1],y:world.land(p[0],p[1])});camNow=null;BRK.out=1})()")
        ev(SETTLE);ev("for(let i=0;i<4;i++)tick(.05,1)")
        pts=ev("[[-40,-30],[-90,-80]].map(q=>facAt(RDR.f,q))")
        for q in pts: walkto(q[0],q[1],9,"inp.run=1")
        ev("RDR.alarm=0;J.act.rd=5;enterRealm(baseRoom());Object.assign(guy,{x:18,z:1.6,yaw:Math.PI/2});S.look=Math.PI/2");run(1.5)
        walkto(RACK.x-2.2 if False else 22.5,3.6,6) if False else None
        ev("Object.assign(guy,{x:RACK.x-3.2,z:RACK.z+3.4,yaw:0});S.look=0");run(1);print(act());doact();run(4)
    print(seg,'frames',n[0]);b.close()
