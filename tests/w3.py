from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK");g.evaluate("setInterval=()=>0;$('sheet').hidden=true;WX.kind='clear';animals=()=>{};GD=null;J.tours={asked:1};mibT=1e9;hitCars=()=>null;traffic=()=>{};others.length=0")
    run=lambda n=4,d=.05:g.evaluate(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    for rnd in range(2):
        g.evaluate("toRoad(0,0,0);camNow=null;CLIMB={x:car.x+Math.cos(car.yaw)*60,z:car.z+Math.sin(car.yaw)*60,y:car.y+5,p:['Test Pass',0,0,9999,''],len:60,d0:60}")
        for i in range(12):
            g.evaluate(f"car.x+=Math.cos(car.yaw)*{4+rnd};car.z+=Math.sin(car.yaw)*{4+rnd};car.v=8;drive=()=>{{}}");run(20)
            if i==3:g.evaluate("$('toast').hidden=true");g.screenshot(path=f'n_u{rnd}.png');print(g.inner_text('#goalT'))
        print(g.evaluate("CLIMB?'still':$('memB').textContent"))
        g.evaluate("$('memory').hidden=true")
    ck('ghost saved',g.evaluate("!!J.ghost['Test Pass']"));print(g.evaluate('gl.getError()'));b.close()
