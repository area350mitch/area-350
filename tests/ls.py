from t1 import *
with sync_playwright() as p:
    b,g=page(p,800,370);g.evaluate(SETTLE);g.wait_for_function("TK");g.evaluate("setInterval=()=>0;$('sheet').hidden=true;GD=null;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();for(let i=0;i<60;i++)blend(.1);for(let i=0;i<4;i++)tick(.05,i*.05);$('toast').hidden=true");g.screenshot(path='ls1.png')
    g.evaluate("guide('drive',TOUR.drive[1]())");g.wait_for_timeout(300);g.screenshot(path='ls2.png');b.close()
