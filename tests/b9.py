from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{}");g.wait_for_function("TK")
    run=lambda n=4,d=.05:g.evaluate(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    g.evaluate("launch()")
    for i in range(7):run(58);g.screenshot(path=f'n_v{i}.png')
    b.close()
