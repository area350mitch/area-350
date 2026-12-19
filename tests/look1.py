from t1 import *
W,H=int(os.environ.get('W',1100)),int(os.environ.get('H',620));out=sys.argv[1]
shots=json.loads(sys.argv[2])
with sync_playwright() as p:
    b,g=page(p,W,H);ev=g.evaluate;ev("$('sheet').hidden=true;GD=null;J.askedSpark=1;J.tours={asked:1,engine:1,time:1};$('toast').hidden=true;S.gx=0;animals=()=>{}")
    ev("clockOf=()=>Date.parse('%s')"%os.environ.get("AT","2026-06-20T15:30-06:00"));el=os.environ.get('EL','45');ev(f"SKY.at=1;WX.kind='clear';SKY.depth=0;SKY.wind=0;FX.snow=0;FX.wet=0;skyTick();for(let i=0;i<90;i++)blend(.1);0")
    for i,(x,z,yaw,*r) in enumerate(shots):
        v=r[0] if r else 0
        ev(f"Object.assign(car,{{x:{x},z:{z},yaw:{yaw},v:{v},steer:0}});car.y=world.ground({x},{z});settle(1);settle(1);camNow=null;");t=time.time();print(ev(SETTLE)[:220],round(time.time()-t,1));ev("for(let i=0;i<40;i++)blend(.1);camNow=null;render(performance.now()/1000,0);$('toast').hidden=true;$('sheet').hidden=true");g.screenshot(path=f'/home/claude/cotest/{out}{i}.png')
    b.close()
