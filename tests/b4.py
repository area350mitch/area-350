from t1 import *
import sys
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{}")
    R="(n,d)=>{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){tick(d,t+i*d)}}"
    run=lambda n=4,d=.03:g.evaluate(f"({R})({n},{d})")
    def sh(n):g.evaluate("$('toast').hidden=true");g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    g.wait_for_function("TK",timeout=20000);run(8);sh('c0')
    g.evaluate("S.look=2.6;camNow=null");run(3);sh('c1');g.evaluate("S.look=0.9;S.tilt=.1;camNow=null");run(3);sh('c2')
    # turn the wheel with a thumb
    g.evaluate("S.look=0;setWheel('holo')");x,y=8+93,780-10-93;g.mouse.move(x,y-80);g.mouse.down();
    import math
    for i in range(12):a=-math.pi/2+i*.1;g.mouse.move(x+math.cos(a)*80,y+math.sin(a)*80)
    run(6);print('steer',g.evaluate("[inp.x,car.steer,wheelA]"));sh('c3');g.mouse.up();run(40);print('back',g.evaluate("[inp.x,car.steer.toFixed(3),wheelA.toFixed(3)]"))
    g.evaluate("S.cam=2;camNow=null");run(3);sh('c4');g.evaluate("S.cam=0;openMap()");print('tags',g.evaluate("TAGS.filter(b=>!b.hidden).length"))
    g.evaluate("S.route={pts:world.maps.values().next().value.lines[0].pts,k:0,len:1}") if 0 else None
    g.evaluate("A.z=15.3");g.evaluate("routeTo&&0")
    for k in g.evaluate("Object.keys(MAPS)"):
        g.evaluate(f"document.querySelector('#looks [data-k={k}]').click()")
        for i in range(14):g.wait_for_timeout(120);g.evaluate("paint()")
        run(3) if k in('holo','real') else None
        if k in('holo','real'):g.evaluate(SETTLE);run(3)
        sh('p_'+k);print(k,g.evaluate("[art.size,M3.on,gl.getError()]"))
    g.evaluate("document.querySelector('#looks [data-k=real]').click()");run(2);g.mouse.click(200,420);print(g.inner_text('#pick'))
    g.evaluate("document.querySelector('#looks [data-k=scan]').click();A.z=10");
    for i in range(14):g.wait_for_timeout(120);g.evaluate("paint()")
    sh('p_far');b.close()
