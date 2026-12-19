from t1b import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);ev=g.evaluate;ev("setInterval;$('sheet').hidden=true")
    print(ev("JSON.stringify([car.x,car.z,field(),(()=>{const r=[];for(let k=0;k<400;k++){const a=k*.7,R=20+k*.75,x=car.x+Math.cos(a)*R,z=car.z+Math.sin(a)*R;if(openAt(x,z,6)&&world.ready(x,z)){let m=0;for(let j=0;j<10;j++){const X=x+Math.cos(j*.628)*16,Z=z+Math.sin(j*.628)*16;m=Math.max(m,openAt(X,Z,2)?Math.abs(world.land(X,Z)-world.land(x,z)):99)}r.push(+m.toFixed(1))}}return r.sort((a,b)=>a-b).slice(0,6)})()])"))
    b.close()
