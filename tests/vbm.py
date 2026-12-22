import sys,os
from t1 import *
seg=sys.argv[1];D=.1;out=f'vm/{seg}';os.makedirs(out,exist_ok=True)
for f in os.listdir(out): os.remove(f'{out}/{f}')
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;n=[0]
    g.add_style_tag(content='#white{display:none!important}')
    def shot(): ev("$('memory').hidden=true");g.screenshot(path=f'{out}/%05d.jpg'%n[0],type='jpeg',quality=85);n[0]+=1
    def run(sec,js=''):
        for i in range(int(sec/D)):
            if js: ev(js)
            ev(f"tick({D},1)");shot()
    def film():
        while ev("!!CUT"): ev(f"tick({D},1)");shot()
    def walkto(x,z,maxs=12,js=''):
        for i in range(int(maxs/D)):
            r=ev(f"(()=>{{const dx={x}-guy.x,dz={z}-guy.z;if(Math.hypot(dx,dz)<.6){{keys.w=0;return 1}}const h=Math.atan2(dz,dx);guy.yaw=h;S.look+=((h-S.look+9.42)%6.283-3.14)*.3;keys.w=1;return 0}})()")
            if js: ev(js)
            ev(f"tick({D},1)");shot()
            if r: break
        ev("keys.w=0")
    AIM="(()=>{const c=CRW2.filter(c=>!c.dead).sort((a,b)=>Math.hypot(a.x-guy.x,a.z-guy.z)-Math.hypot(b.x-guy.x,b.z-guy.z))[0];if(!c)return;const y=(c.st==='ceil'?c.y-.3:c.y+.35);const dx=c.x-guy.x,dz=c.z-guy.z,dy=y-(guy.y+1.68);const L=Math.atan2(dz,dx),T=(.08-Math.atan2(dy,Math.hypot(dx,dz)))/.9;S.look+=(L-S.look)*.35;S.tilt+=(T-S.tilt)*.35})()"
    ev("setInterval=()=>0;$('sheet').hidden=true;J.askedSpark=1;J.tours={asked:1,engine:1,time:1};S.gx=1;J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1,gun:1,rngDone:1,gFirst:1,gHits:10,smile1:1,p3:1};J.parts=['barrel'];0");g.wait_for_timeout(1500)
    if seg=='a':
        ev("enterRealm(goldMine());S.look=0");run(2.5)
        walkto(9,0,8)
        ev("GN.aimOn=true");run(1.2,AIM)
        for k in range(5):
            run(.6,AIM);ev("gFire(false)");run(.5,AIM)
            if ev("CRW2.slice(0,2).every(c=>c.dead)"): break
        ev("GN.aimOn=false");run(.6);walkto(14,-1.2,6);ev("R_.action()&&R_.action()[1]()");film();run(1.5)
    if seg=='b':
        ev("enterRealm(goldMine());CRW2.forEach(c=>c.dead=1);Object.assign(guy,{x:96,z:-4,yaw:0});S.look=0");run(1)
        walkto(110,-4,8);L0="MLEG[0]";ev("(()=>{})()")
        walkto(*ev("[MLEG[0].x-Math.cos(MLEG[0].a)*2.2,MLEG[0].z-Math.sin(MLEG[0].a)*2.2]"),8);ev("R_.action()&&R_.action()[1]()");film()
        ev("GN.aimOn=true");run(1.2,AIM)
        for k in range(10):
            run(.5,AIM);ev("gFire(false)");run(.4,AIM)
            if ev("CRW2.every(c=>c.dead)"): break
            if ev("GN.ammo")==0: run(1.3)
        ev("GN.aimOn=false");run(.5)
        walkto(*ev("[MLEG[1].x-Math.cos(MLEG[1].a)*2.2,MLEG[1].z-Math.sin(MLEG[1].a)*2.2]"),10);ev("R_.action()&&R_.action()[1]()");film();run(1.5)
        ev("leaveRealm();J.act.p3=2;J.act.legs=2");ev("enterRealm(baseRoom());Object.assign(guy,{x:1,z:4.5,yaw:-.3});S.look=-.3");run(5)
    print(seg,'frames',n[0]);b.close()
