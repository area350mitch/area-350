from t1 import *
D="""async()=>{let t=0,off=0,stuck=0,min=1e9,worst=0;const g0=S.goal;while(S.auto&&t<1500&&stuck<400){for(let i=0;i<20;i++){drive(1/60)}t+=20/60;const a=performance.now();world.stream(cx(),cz(),30);worst=Math.max(worst,performance.now()-a);if(!world.ready(car.x,car.z)||Math.abs(car.v)<.4){stuck++;await new Promise(r=>setTimeout(r,60))}else{stuck=0;if(Math.random()<.3)await new Promise(r=>setTimeout(r,4))}const r=world.roadAt(car.x,car.z,car.y,true);if(!r||r.d>r.half+1.5)off++}const [x,z]=world.xz(g0.lon,g0.lat);return `${S.goal?'BAD':'OK'} ${t|0}s off ${off} end ${Math.hypot(car.x-x,car.z-z)|0}m stuck ${stuck} v ${car.v.toFixed(1)} worst tile ms ${worst|0} ${$('toast').textContent}`}"""
with sync_playwright() as p:
    b,g=page(p,412,860);print(g.evaluate(SETTLE))
    for n,lo,la in(('Kittredge',-105.2997,39.6547),('Stagecoach',-105.335,39.655),('school',-105.3337,39.6205),('hills',-105.296,39.6225)):
        g.evaluate("async p=>{await routeTo(p);setAuto(true)}",dict(n=n,lon=lo,lat=la));print(n,g.evaluate("S.route&&S.route.len|0"),g.evaluate(D))
    print(g.evaluate(SETTLE));g.screenshot(path='b1.png')
    g.evaluate("openMap()");g.wait_for_timeout(4000);g.fill('#q','Duran');g.press('#q','Enter');g.wait_for_timeout(1500);g.screenshot(path='b2.png');g.evaluate("shut()")
    g.evaluate("enter(-105.3187,39.6331,3.1)");g.wait_for_function('S.ready',timeout=60000);g.evaluate("S.time='night'");g.evaluate(SETTLE);g.evaluate("for(let i=0;i<120;i++)blend(.05);tick(.016,1)");g.screenshot(path='b3.png')
    g.evaluate("S.time='day';for(let i=0;i<120;i++)blend(.05);tick(.016,1)");g.screenshot(path='b4.png');b.close()
