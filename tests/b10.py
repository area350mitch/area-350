from t1 import *
with sync_playwright() as p:
    b,g=page(p,800,390);g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true;$('toast').hidden=true");g.wait_for_function("TK");g.evaluate("for(let i=0;i<4;i++)tick(.016,1)");g.screenshot(path='n_h0.png');g.evaluate("openMap()");g.wait_for_timeout(900);g.evaluate("paint()");g.screenshot(path='n_h1.png');g.evaluate("$('mapx').click()")
    for f in('map2','map3'):pass
    print(g.evaluate("()=>{const T=n=>{const t=performance.now();for(let i=0;i<n;i++)tick(.033,1+i*.033);gl.finish();return ((performance.now()-t)/n).toFixed(1)};const tk=TK;const a=T(15);TK=null;const b=T(15);TK=tk;return 'frame ms, new truck '+a+' old truck '+b}"))
    b.close()
