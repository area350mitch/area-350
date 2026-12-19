from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{}");g.wait_for_function("TK")
    run=lambda n=4,d=.05:g.evaluate(f"((n,d)=>{{let t=performance.now()/1000;for(let i=0;i<n;i++){{tick(d,t+i*d)}}}})({n},{d})")
    g.evaluate("shrink()");run(60);run(60);D="JSON.stringify([guy,S.look,S.tilt,S.foot,puffs.length,gl.getError(),$('white').style.opacity,!!CUT,!!R_])"
    print(g.evaluate(D));g.screenshot(path='n_x0.png');run(5);print(g.evaluate(D));g.evaluate("S.look=0");run(2);g.screenshot(path='n_x1.png')
    # passes: straight-line test of the finder on the fake town
    g.evaluate("leaveRealm()");g.wait_for_timeout(200);print('white',g.evaluate("$('white').style.opacity"));b.close()
