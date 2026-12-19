from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{}");g.wait_for_function("TK")
    R="(n,d)=>{let t=performance.now()/1000;for(let i=0;i<n;i++){tick(d,t+i*d)}}"
    run=lambda n=4,d=.03:g.evaluate(f"({R})({n},{d})")
    def sh(n):g.evaluate("$('toast').hidden=true");g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    g.evaluate("EK||=engKit();enterRealm(engineRoom())");run(3);sh('x0');g.evaluate("S.look=.9");run(3);sh('x1');g.evaluate("S.look=-1.2;S.tilt=.1");run(3);sh('x2');print(g.evaluate("JSON.stringify([guy.x,guy.y,guy.z,S.tilt,puffs.length,innerWidth])"));g.evaluate("leaveRealm(true)")
    for k in('dino','gold','future'):
        g.evaluate(f"openGate('{k}');FX.lock=false;passGate()");g.wait_for_timeout(700);run(3);g.evaluate("GATE.t=-99;GATE.x+=900")
        if k=='dino':
            for i,n in enumerate(('stego','apato','allo')):
                g.evaluate(f"()=>{{const a=herd.find(a=>a.k=='{n}')||(herd.push({{k:'{n}',x:0,z:0,y:0,yaw:0,v:0,t:9,run:0,st:0,s:.5}}),herd.at(-1)),d={dict(stego=15,apato=24,allo=16)[n]};for(const q of herd)if(q!==a){{q.x=car.x+300}}a.x=car.x+Math.cos(car.yaw)*d;a.z=car.z+Math.sin(car.yaw)*d;a.y=world.land(a.x,a.z);a.yaw=car.yaw+1.9;a.go=false;a.v=0;a.t=9}}");run(1);sh('y%d'%i)
        else:
            run(3);sh('z_'+k);g.evaluate("()=>{const t=SHACKS[0]||TOWERS[0];S.look=Math.atan2(t.z-car.z,t.x-car.x);camNow=null}");run(1);sh('zz_'+k);g.evaluate("S.look=0")
        g.evaluate("goNow()")
    b.close()
