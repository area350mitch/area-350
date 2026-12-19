from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK");g.evaluate("setInterval=()=>0;$('sheet').hidden=true")
    run=lambda n=4,d=.05:g.evaluate(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    for i in range(8):
        g.evaluate("keys.w=1");run(20);print(g.evaluate("[car.v.toFixed(2),car.x.toFixed(1),car.z.toFixed(1),S.foot,S.stop,keys.w,CUT,S.auto,J.fuel,!!S.anim]"))
    b.close()
