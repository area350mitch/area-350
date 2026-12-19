from t1 import *
with sync_playwright() as p:
    b,g=page(p,1100,620);g.evaluate("S.sound=false")
    print(g.evaluate("""async()=>{for(let i=0;i<900;i++){world.stream(cx(),cz(),40);traffic(1/20);if(i%10==0)await new Promise(r=>setTimeout(r,10))}const off=others.map(o=>{const r=world.roadAt(o.x,o.z,o.y,true);return r?+(r.d-r.half).toFixed(1):'none'});return JSON.stringify({n:others.length,off,v:others.map(o=>+o.v.toFixed(1))})}"""))
    print(g.evaluate(SETTLE))
    g.evaluate("""()=>{let o=others[0];for(const [k,sh] of [[0,0],[1,1],[2,2]]){const q=others[k]||(others[k]={...o});q.shape=SHAPES[sh];q.x=car.x+Math.cos(car.yaw)*(9+k*8)+Math.sin(car.yaw)*(k%2?4:4.2);q.z=car.z+Math.sin(car.yaw)*(9+k*8)-Math.cos(car.yaw)*(k%2?4:4.2);q.y=world.ground(q.x,q.z,car.y);q.yaw=car.yaw+(k==1?Math.PI:.5);q.pitch=0;q.color=PAINTS[[3,4,0][k]]}for(let i=0;i<3;i++)render(1,.016)}""");g.screenshot(path='d1.png')
    for i in range(3): g.evaluate("S.ready&&(S.parkHome=true);keep.set('home',{lon:-105.3325,lat:39.6415});enter(-105.3325,39.6415)");g.wait_for_function('S.ready',timeout=90000);break
    print(g.evaluate(SETTLE));print(g.evaluate("JSON.stringify([garage,car.x,car.z,car.y])"));g.evaluate("S.look=2.5;camNow=null;tick(.016,1)");g.screenshot(path='d2.png')
    print('drive out',g.evaluate("()=>{S.look=0;S.stop=true;for(let i=0;i<260;i++){inp.gas=1;drive(1/60)}inp.gas=0;return JSON.stringify([Math.hypot(car.x-garage.x,car.z-garage.z),car.v])}"));g.evaluate("S.look=2.6;camNow=null;tick(.016,1);");g.screenshot(path='d3.png');print(g.evaluate("gfx.gl.getError()"))
    g.evaluate("startSound();S.sound=true;soundTick();horn()");g.set_viewport_size({'width':780,'height':360});g.evaluate("S.look=0;camNow=null;for(let i=0;i<3;i++)tick(.016,1)");g.screenshot(path='d4.png');b.close()
