from t1old import *
import sys
only=sys.argv[1:] 
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{}")
    R="(n,d)=>{let t=performance.now()/1000;const r=render;render=()=>{};for(let i=0;i<n;i++){if(i==n-1)render=r;tick(d,t+i*d)}render=r}"
    def run(n=30,d=.05):g.evaluate(f"({R})({n},{d})")
    def sh(n):g.evaluate("$('toast').hidden=true");g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    W=lambda k:not only or k in only
    if W('town'):
        g.evaluate("loadPeople()");g.wait_for_function("PP",timeout=30000)
        g.evaluate("()=>{const p=poisNear(1e4,isFood)[0];toRoad(p.p[0],p.p[1],0);const c=Math.cos(car.yaw),s=Math.sin(car.yaw);const r=world.nearestRoad(car.x-c*40,car.z-s*40);const y=car.yaw;toRoad(car.x-c*40,car.z-s*40,y)}");g.evaluate(SETTLE);run(5);g.wait_for_timeout(400);run(40)
        print(g.evaluate("JSON.stringify([tagL.map(p=>[p.n,p.d|0,p.h]),signL.length,folk.map(f=>[Math.hypot(f.x-car.x,f.z-car.z)|0,f.v])])"));print('tags',g.evaluate("TAGS.filter(b=>!b.hidden).map(b=>b.innerText)"));sh('t1')
        g.evaluate("S.foot=true;const q=signL[0].q;guy.x=q[0]+Math.cos(q[3])*8;guy.z=q[1]+Math.sin(q[3])*8;guy.y=q[2];S.look=q[3]+Math.PI;camNow=null;for(let i=0;i<3;i++)person(i+3,q[0]+Math.cos(q[3])*(2+i)-Math.sin(q[3])*(i*1.6-1.6),q[1]+Math.sin(q[3])*(2+i)+Math.cos(q[3])*(i*1.6-1.6),q[3]+i-1,{})");run(15);sh('t2')
        g.evaluate("S.foot=false;while(folk.length)freeFolk(folk[0])")
    if W('ship'):
        g.evaluate("J.ship=SHIP.map((s,i)=>i);wakeShip(true)")
        for i,n in enumerate((70,90,40,90,130)):run(n);print(g.inner_text('#cap'));sh(f's{i}')
        run(130);ck('film over',g.evaluate("!CUT&&!FX.lock&&!!ST.wake"))
        g.wait_for_timeout(700);sh('s5');g.evaluate("$('sheet').hidden=true")
    if W('ufo'):
        g.evaluate("ufoChase()");run(40);g.evaluate("keys.w=1;setAuto&&0");run(30);sh('u0');print(g.inner_text('#goal'))
        g.evaluate("UF.sig=1");run(60);g.evaluate("keys.w=0;car.v=0;const o=UF.o;car.x=o.x-Math.cos(o.yaw)*16;car.z=o.z-Math.sin(o.yaw)*16;car.yaw=o.yaw;settle(1);camNow=null");run(10);sh('u1');g.evaluate("car.x=UF.o.x;car.z=UF.o.z;car.v=3");run(3);ck('beam',g.evaluate("!!CUT"));run(90);sh('u2');run(80);sh('u3');run(100);ck('ufo done',g.evaluate("!CUT&&!!ST.ufo"),g.evaluate("JSON.stringify(ST)"))
    if W('engine'):
        g.evaluate("$('memory').hidden=true;$('sheet').hidden=true;shrink()");run(60);sh('e0');run(60);run(10);ck('in engine',g.evaluate("!!HOOK.realm"));g.wait_for_timeout(200);sh('e1')
        g.evaluate("guy.x=-5.5;guy.z=3.2;S.look=.9;camNow=null");run(12);sh('e2');print(g.inner_text('#door'));
        for x,z in((24.4,2.0),(-4.4,3.4),(6,-3.4),(-22.4,-3.2)):
            g.evaluate(f"guy.x={x};guy.z={z};guy.y=2");run(2);g.evaluate("door()");run(50);ck('fixed',not g.evaluate("$('sheet').hidden"),g.inner_text('#door'));g.evaluate("$('sheetB').firstChild?.click()")
        g.wait_for_timeout(900);ck('engine done',g.evaluate("!!ST.shrink"));sh('e3');g.evaluate("$('memory').hidden=true;$('leave').click()");run(5);ck('grew back',g.evaluate("!HOOK.realm&&!S.foot"));sh('e4')
    for k in('dino','gold','future'):
        if W(k):
            g.evaluate(f"$('memory').hidden=true;$('sheet').hidden=true;openGate('{k}')");run(30);ck('gate',g.evaluate("!!GATE"),g.inner_text('#toast'));
            if not g.evaluate("!!GATE"):continue
            g.evaluate("car.yaw=Math.atan2(GATE.z-car.z,GATE.x-car.x);car.x=GATE.x-Math.cos(GATE.yaw)*18;car.z=GATE.z-Math.sin(GATE.yaw)*18;car.yaw=GATE.yaw;settle(1);camNow=null");run(5);sh(k+'0');g.evaluate("car.x=GATE.x;car.z=GATE.z");run(2);g.wait_for_timeout(900);run(20);ck('era',g.evaluate(f"ERA.k=='{k}'"));sh(k+'1')
            print(g.evaluate("JSON.stringify([herd.map(a=>[a.k,Math.hypot(a.x-car.x,a.z-car.z)|0]),SHACKS.length,TOWERS&&TOWERS.length,!!TRAIN,LOOT.l.length])"),g.inner_text('#goal'))
            g.evaluate("()=>{const t=herd[0]||SHACKS[0]||TOWERS&&TOWERS[0];if(!t)return;const d=t.k==='apato'?22:t.v!=null&&TOWERS?120:13;const a=1.2;car.x=t.x-Math.cos(a)*d;car.z=t.z-Math.sin(a)*d;car.yaw=a;car.v=0;settle(1);settle(1);camNow=null;S.cam=0}");run(12);sh(k+'2')
            g.evaluate("()=>{const t=herd.find(a=>a.k=='allo');if(t){car.x=t.x-9;car.z=t.z;car.yaw=0;settle(1);camNow=null}else if(TRAIN){const o=TRAIN.o;car.yaw=o.yaw;car.x=o.x-Math.cos(o.yaw)*30;car.z=o.z-Math.sin(o.yaw)*30;settle(1);camNow=null}}");run(8);sh(k+'3')
            for i in range(5):g.evaluate("()=>{if(LOOT){const q=LOOT.l[0];car.x=q.x;car.z=q.z}}");run(2)
            g.wait_for_timeout(200);ck('era done',g.evaluate(f"!!ST.{k}"),g.inner_text('#goal'));sh(k+'4');g.evaluate("$('memory').hidden=true;$('leave').click()");run(5);ck('today',g.evaluate("!ERA.k&&$('leave').hidden"))
    if W('mine'):
        g.evaluate("$('memory').hidden=true;GHOST.push(['Testville',here()[1],here()[0],'']);ghostAt=null");run(5);ck('mine door',g.evaluate("!!MINE"))
        g.evaluate("S.foot=true;guy.x=MINE.x+Math.cos(MINE.yaw)*9;guy.z=MINE.z+Math.sin(MINE.yaw)*9;guy.y=MINE.y;S.look=MINE.yaw+Math.PI;camNow=null");run(8);sh('m0');g.evaluate("guy.x=MINE.x+Math.cos(MINE.yaw)*2.5;guy.z=MINE.z+Math.sin(MINE.yaw)*2.5");run(3);print(g.inner_text('#door'));g.evaluate("door()");g.wait_for_timeout(1500);run(5);ck('in mine',g.evaluate("!!HOOK.realm"));sh('m1')
        g.evaluate("inp.y=-1");run(40);g.evaluate("inp.y=0");sh('m2')
        # walk to the crystal by asking the maze for the farthest open cell
        g.evaluate("()=>{let b=null;for(let i=0;i<11;i++)for(let j=0;j<11;j++)if(!R_.solid(i*5,j*5,.3)){guy.x=i*5;guy.z=j*5;guy.y=0;R_.tick(.01,1);if(/right here/.test($('goalT').textContent)){b=[i,j];break}}return b}");run(8);sh('m3');run(5);ck('crystal',g.evaluate("!!ST.mine"),g.inner_text('#goal'));g.evaluate("$('memory').hidden=true;$('leave').click()");run(4);ck('out of mine',g.evaluate("!HOOK.realm&&S.foot"));sh('m4');g.evaluate("S.foot=false;GHOST.pop()")
    if W('story'):
        g.evaluate("journal('Story')");g.wait_for_timeout(200);sh('j')
    print('gl',g.evaluate('gl.getError()'));b.close()
