from t1b import *
import sys
only=sys.argv[1:];W=lambda k:not only or k in only
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x,flush=True)
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate;ev("setInterval0=setInterval;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};J.suits=Object.keys(BONUS);J.hats=Object.keys(HATS);WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;loadPeople()");g.wait_for_function("PP",timeout=30000)
    run=lambda n=4,d=.05:ev(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    def sh(n):ev("$('toast').hidden=true");g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    tm=lambda z:ev(f"clockOf=()=>Date.parse('{z}');skyTick();for(let i=0;i<90;i++)blend(.1)")
    def reset():ev("MQ=null;offer=null;$('mqb').hidden=true;TOW=STUCK=null;COP=null;goal(null);$('memory').hidden=$('sheet').hidden=true;if(S.fly)S.fly=false;S.foot=false;hudMode();toRoad(0,0,0);car.v=0;S.look=0;S.cam=0;camNow=null;J.cash=40;boostN=0;crashT=0;white(0)");run(3)
    won=lambda k:ev(f"mqStat('{k}')")>=1 and ev("!MQ")
    acc=lambda:(ev("$('mqb').click()"),g.wait_for_timeout(500),run(2))
    tm('2026-08-18T19:00:00Z')
    if W('menu'):ev("surprises()");sh('Q_menu');reset()
    if W('pizza'):
        ok=ev("START.pizza(1)");ck('pizza offer',ok)
        if not ok:ev("(()=>{const p=poisNear(1e4,isFood)[0];if(p){toRoad(p.p[0],p.p[1],0)}})()");run(6);ok=ev("START.pizza(1)");ck('pizza offer2',ok,ev("poisNear(5000).length"))
        if ok:
            sh('Q_offer');acc();ev("car.x=MQ.a.p[0]+5;car.z=MQ.a.p[1]+5;car.v=0");run(2);ck('got it',ev("MQ.st")==1);ev("S.look=.6");run(2);sh('Q_pizza');ev("car.x=MQ.b.p[0]+5;car.z=MQ.b.p[1]+5;car.v=0");run(2);ck('pizza',won('pizza'),g.inner_text('#goal'));sh('Q_won')
        reset()
    if W('tow'):ck('tow',ev("START.tow(1)"));reset()
    if W('bank'):
        ck('bank offer',ev("START.bank(1)"));acc();run(30);sh('Q_bank');print(g.inner_text('#goal'))
        for i in range(60):
            if not ev("!!MQ"):break
            ev("MQ&&(car.x=MQ.R.x-Math.cos(MQ.R.yaw)*5,car.z=MQ.R.z-Math.sin(MQ.R.yaw)*5,car.yaw=MQ.R.yaw,car.v=12)");run(4)
            if i==1:ev("S.look=.5");run(1);sh('Q_bank2')
        ck('bank',won('bank'),ev("[mqStat('bank'),MQ&&MQ.R.hp]"));reset()
    if W('fire'):
        ok=ev("START.fire(1)");ck('fire offer',ok)
        if ok:
            acc();ck('fire on',ev("!!MQ"));run(40);ev("(()=>{const p=MQ.P[0];car.x=p.rx;car.z=p.rz;car.yaw=p.yaw;car.v=0})()");run(60);sh('Q_fire')
            for i in range(4):
                if not ev("MQ&&!!MQ.P.find(p=>!p.in)"):break
                ev("(()=>{const p=MQ.P.find(p=>!p.in);car.x=p.rx;car.z=p.rz;car.yaw=p.yaw;car.v=0})()");run(2);ev("(()=>{const a=action();a&&a[1]()})()")
            ck('all in',ev("MQ&&MQ.P.every(p=>p.in)"),ev("MQ&&MQ.got"));ev("MQ&&(MQ.run=300)");run(2);ck('fire',won('fire'),g.inner_text('#goal'))
        reset()
    if W('gold'):
        ev("S.foot=true;hudMode();guy.x=car.x+5;guy.z=car.z+5;guy.y=world.land(guy.x,guy.z);HOOK.clr=()=>[guy.x,guy.z,20];START.gold();MQ.n=9");run(4)
        for i in range(20):
            if not ev("!!MQ"):break
            ev("MQ.act(MQ)[1]()");run(10)
            if i==9:sh('Q_gold')
        ck('gold',won('gold'));ev("HOOK.clr=null");reset()
    if W('monster'):
        ok=ev("START.monster(1)");ck('monster offer',ok)
        if ok:
            acc();run(4);sh('Q_mon')
            for i in range(30):
                if not ev("!!MQ"):break
                ev("(()=>{const c=MQ.L.find(c=>!c.hit);car.x=c.x;car.z=c.z;car.yaw=c.yaw;car.v=9})()");run(2)
                if i==3:ev("S.look=2.2");run(3);sh('Q_mon2');ev("S.look=0")
            ck('monster',won('monster'),ev("MQ&&MQ.n"))
        reset()
    if W('derby'):
        ok=ev("START.derby()");print('derby field',ok)
        if not ok:ev("field=undefined" if 0 else "0");
        if ok:
            acc();g.wait_for_timeout(700);run(50);sh('Q_derby');ev("S.look=.8;S.tilt=.5");run(20);sh('Q_derby2');print(g.inner_text('#goal'))
            for i in range(200):
                if not ev("!!MQ"):break
                ev("(()=>{MQ.me=6;const c=MQ.C.find(c=>c.hp>0);if(c){car.yaw=Math.atan2(c.z-car.z,c.x-car.x);car.x=c.x-Math.cos(car.yaw)*5;car.z=c.z-Math.sin(car.yaw)*5;car.v=12}})()");run(6)
            ck('derby',won('derby'),g.inner_text('#goal'));g.wait_for_timeout(500)
        reset()
    if W('plow'):
        ev("FX.snow=.9");ok=ev("START.plow(1)");ck('plow offer',ok)
        if ok:
            acc();run(6);ev("S.look=.5");run(2);sh('Q_plow');ev("S.look=0")
            for i in range(90):
                if not ev("!!MQ"):break
                ev("(()=>{const b=MQ.D[0];if(b){const o=onRoad(b.x,b.z,car.yaw);car.yaw=o.yaw;car.x=b.x-Math.cos(car.yaw)*3;car.z=b.z-Math.sin(car.yaw)*3;car.v=8}})()");run(1)
            ck('plow',won('plow'),g.inner_text('#goal'))
        ev("FX.snow=0");reset()
    tm('2026-08-19T04:00:00Z')
    if W('ghost'):
        ev("S.foot=true;hudMode();HOOK.clr=()=>[guy.x,guy.z,14];guy.x=car.x+12;guy.z=car.z+12;guy.y=world.land(guy.x,guy.z)");ok=ev("START.ghost(1)");ck('ghost on',ok)
        for i in range(8):
            if not ev("!!MQ"):break
            ev("(()=>{const q=MQ.l[0];guy.x=q.x-3;guy.z=q.z;guy.y=world.land(guy.x,guy.z);S.look=0;S.tilt=.12})()");run(40);ev("(()=>{const q=MQ.l[0];guy.x=q.x-4;guy.z=q.z;guy.y=world.land(guy.x,guy.z);S.look=0})()");run(2)
            if i==0:sh('Q_ghost')
            ev("(()=>{const a=action();if(a&&/picture/.test(a[0]))a[1]()})()");run(2)
        ck('ghost',won('ghost'),ev("MQ&&[MQ.n,MQ.bd]"));ev("HOOK.clr=null");reset()
    if W('taxi'):
        ok=ev("START.taxi(1)");ck('taxi offer',ok)
        if ok:
            acc();ev("(()=>{const p=MQ.p;car.x=p.rx-Math.cos(p.yaw)*6;car.z=p.rz-Math.sin(p.yaw)*6;car.yaw=p.yaw;car.v=0})()");run(3);sh('Q_taxi');ev("action()[1]()");ev("S.look=.5");run(3);sh('Q_taxi2');ev("MQ.far=1899;MQ.good=9;MQ.tot=10;car.v=6");run(5);ck('taxi',won('taxi'),g.inner_text('#goal'))
        reset()
    if W('hiker'):
        ev("flyMode();S.alt=30");run(30);ok=ev("START.hiker(1)");ck('hiker offer',ok)
        if ok:
            acc();ck('on',ev("!!MQ"));ev("car.x=MQ.q[0]+4;car.z=MQ.q[1]");run(20);ev("S.tilt=.7");run(2);sh('Q_hiker');ev("action()[1]()");run(60);ck('hiker',won('hiker'),g.inner_text('#goal'))
        reset()
    if W('contest'):
        ev("S.foot=true;hudMode();FI={st:'wait',t:0,w:99,a:0,x:guy.x+5,z:guy.z,y:guy.y,gx:guy.x,gz:guy.z,ten:0,left:0};START.contest();MQ.best=40;MQ.t=239.9;MQ.tick0=1");run(4);ck('contest',ev("!MQ"));ev("FI=null");reset()
    print('gl',ev('gl.getError()'));b.close()
