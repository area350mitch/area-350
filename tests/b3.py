from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);print(g.evaluate("""()=>{$('sheet').hidden=true;let c;HOOK.draw.push((t,s,q)=>c=q);tick(.016,1);tagT=0;tick(.016,1);return JSON.stringify([c.VP.length,poisNear(300).map(p=>{const q=M.clip(c.VP,[p.p[0]-cx(),world.land(p.p[0],p.p[1])+(p.h||7.5),p.p[1]-cz()]);return [p.n,p.d|0,p.h,...q.map(v=>+v.toFixed(2))]})])}"""));
    print(g.evaluate("[S.tags,TAGS.map(b=>[b.hidden,b.style.transform,b.p?.n])]"));b.close()
