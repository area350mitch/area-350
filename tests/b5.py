from t1 import *
with sync_playwright() as p:
    b,g=page(p,900,560);g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{};document.querySelectorAll('body>*:not(canvas)').forEach(e=>e.style.opacity=0)");g.wait_for_function("TK",timeout=20000);g.evaluate("for(let i=0;i<60;i++)blend(.1)")
    for i,(a,h,d) in enumerate([(.6,2.2,8),(-.7,1.8,8),(2.5,2.6,9),(-2.4,3.4,9)]):
        g.evaluate(f"()=>{{const a=car.yaw+{a};Object.defineProperty(HOOK,'cam2',{{configurable:true,get:()=>()=>lookCam([Math.cos(a)*{d},car.y+{h},Math.sin(a)*{d}],[0,car.y+1.4,0],.8,.2)}});for(let i=0;i<3;i++)tick(.016,1)}}");g.screenshot(path=f'n_k{i}.png')
    b.close()
