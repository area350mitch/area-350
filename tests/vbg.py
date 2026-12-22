import sys,os
from t1 import *
seg=sys.argv[1];D=.1;out=f'vg/{seg}';os.makedirs(out,exist_ok=True)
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
    ev("setInterval=()=>0;$('sheet').hidden=true;J.askedSpark=1;J.tours={asked:1,engine:1,time:1};S.gx=1;0")
    if seg=='e':
        ev("J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1};J.parts=['barrel','scope','battery'];0");g.wait_for_timeout(1500)
        ev("enterRealm(baseRoom());Object.assign(guy,{x:BENCH.x,z:BENCH.z+1.6,yaw:-1.57});S.look=-1.57;for(let i=0;i<5;i++)tick(.05,1)")
        run(1);ev("R_.action()[1]()");film();run(1.5)
    if seg=='f':
        ev("J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1,gun:1};J.parts=['barrel','scope'];0");g.wait_for_timeout(1500)
        ev("enterRealm(baseRoom());Object.assign(guy,{x:LANE.x,z:LANE.z,yaw:Math.PI});S.look=Math.PI;S.tilt=0;for(let i=0;i<5;i++)tick(.05,1)")
        run(2.5)
        def aimAt(i): return f"(()=>{{const t=GN.tg[{i}];const dx=t.x-guy.x,dz=t.z-guy.z,dy=t.y-(guy.y+1.68);const L=Math.atan2(dz,dx),p=Math.atan2(dy,Math.hypot(dx,dz)),T=(.08-p)/.9;S.look+=(L-S.look)*.25;S.tilt+=(T-S.tilt)*.25;}})()"
        ev("GN.aimOn=true");run(1)
        run(1,aimAt(0));ev("gFire(false)");run(3.5)
        ev("GN.aimOn=true");run(.8)
        for i in range(1,7):
            for k in range(4):
                if ev(f"GN.tg[{i}].dead"): break
                if i==6 and k==0: ev("GN.zoom=1")
                run(.9,aimAt(i))
                if i==5 and k==0:
                    ev("GN.hold=0");run(.8);ev("GN.hold=-1;gFire(true)")
                else: ev("gFire(false)")
                run(.4)
                if ev("GN.ammo")==0: run(1.6)
        ev("GN.zoom=0;GN.aimOn=false");run(2)
    if seg=='g':
        ev("J.act={base:1,clue1:1,rd:6,rdP:1,orb2:1,pc2:1,gun:1,rngDone:1,gFirst:1};J.parts=['barrel','scope'];0");g.wait_for_timeout(1500)
        ev("enterRealm(baseRoom());Object.assign(guy,{x:TVP.x-1.2,z:TVP.z+2.4});for(let i=0;i<5;i++)tick(.05,1)")
        ev("staticFilm()");film();run(2)
    print(seg,'frames',n[0]);b.close()
