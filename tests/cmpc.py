from t1 import *
with sync_playwright() as p:
    b,g=page(p,412,860);ev=g.evaluate;print(ev(SETTLE)[:80]);ev("door();for(let i=0;i<4;i++)tick(.016,1);S.foot&&0");print(ev("JSON.stringify([S.foot,nearTruck(),world.roadAt(car.x,car.z)?.d,world.roadAt(car.x,car.z)?.half])"));ev("makeCamp();for(let i=0;i<4;i++)tick(.016,1)");print(ev("JSON.stringify([camp&&[camp.x-car.x,camp.z-car.z],[guy.x-car.x,guy.z-car.z],$('door').textContent,$('toast').textContent,nearRv()])"));b.close()
