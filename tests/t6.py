from t1 import *
D="""async()=>{let t=0,off=0,stuck=0,log=[];const g0=S.goal;while(S.auto&&t<1500&&stuck<400){for(let i=0;i<20;i++){drive(1/60)}traffic(1/3/1);t+=20/60;world.stream(cx(),cz(),30);if(!world.ready(car.x,car.z)||Math.abs(car.v)<.4){stuck++;await new Promise(r=>setTimeout(r,60))}else{stuck=0;if(Math.random()<.3)await new Promise(r=>setTimeout(r,4))}const r=world.roadAt(car.x,car.z,car.y,true);if(!r||r.d>r.half+1.5){off++;if(off%30==1){const q=world.roadAt(car.x,car.z,null,true);log.push([t|0,r?(r.d-r.half).toFixed(1):'none',q?q.L.cls+' '+q.half+' d'+q.d.toFixed(1)+' dy'+(q.y-car.y).toFixed(1):'-',car.v.toFixed(0),S.route?follow().toFixed(1):'',S.route?.k].join('|'))}}}const [x,z]=world.xz(g0.lon,g0.lat);return `${S.goal?'BAD':'OK'} ${t|0}s off ${off} end ${Math.hypot(car.x-x,car.z-z)|0} ${log.join('  ')}`}"""
import random
with sync_playwright() as p:
    b,g=page(p,412,860);g.evaluate(SETTLE);random.seed(4);R=[q for q,i in zip(fake.RD,fake.RI) if i[2]>=1 and len(q)>3 and -105.35<q[0][0]<-105.29 and 39.61<q[0][1]<39.66]
    T=[(-105.335,39.655),(-105.3337,39.6205),(-105.296,39.6225)]+[random.choice(R)[1] for _ in range(5)]
    for lo,la in T:
        g.evaluate("async p=>{await routeTo(p);setAuto(true)}",dict(n='x',lon=lo,lat=la));print(g.evaluate("S.route&&S.route.len|0"),g.evaluate(D) if g.evaluate("S.auto") else 'no route')
    b.close()
