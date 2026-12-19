from t1 import *
with sync_playwright() as p:
    b,g=page(p,300,300);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.askedSpark=1;S.gx=2;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0");ev("scene4(true)");g.wait_for_function("CUT",timeout=90000)
    print(ev("JSON.stringify([farBack(),[2,10,20,40,60,90,140].map(d=>!!backSpot(d)),[2,10,20,40,60,90,140,220].map(d=>{const o=roadAhead(d,car.x,car.z,car.yaw);return o?[o.x-car.x|0,o.z-car.z|0]:0}),[2,10,20,40,60,90,140].map(d=>{const o=roadAhead(d,car.x,car.z,car.yaw+Math.PI);return o?[o.x-car.x|0,o.z-car.z|0]:0}),world.nearestRoad(car.x,car.z).d])"));b.close()
