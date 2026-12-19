from t1 import *
import sys
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
only=sys.argv[1:];W=lambda k:not only or k in only
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK");g.evaluate("setInterval=()=>0;$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals0=animals;animals=()=>{};GD=null;J.tours={asked:1,engine:1,time:1}")
    run=lambda n=4,d=.05:g.evaluate(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    def sh(n,k=1):
        if k:g.evaluate("$('toast').hidden=true")
        g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    if W('drive'):
        g.evaluate("keys.w=1");run(160);sh('g0');print('mph',g.evaluate("Math.round(car.v*2.237)"));g.evaluate("keys.w=0;car.v=0")
        g.evaluate("guide('drive',TOUR.drive[1]())");g.wait_for_timeout(300);sh('g1');
        for i in range(4):g.evaluate("gdNext()")
        g.wait_for_timeout(200);sh('g2');g.evaluate("gdNext();gdNext();gdNext()");g.evaluate("gdPlace()");sh('g3');g.evaluate("$('gstop').click()")
    if W('hood'):
        g.evaluate("S.foot=true;hudMode();const c=Math.cos(car.yaw),s=Math.sin(car.yaw);guy.x=car.x+c*4.6;guy.z=car.z+s*4.6;guy.y=car.y;S.look=car.yaw+Math.PI;camNow=null");run(4);ck('hood',g.inner_text('#door')=='Shrink into the engine',g.inner_text('#door'));g.evaluate("door()");sh('g4');g.evaluate("$('sheetB').children[1].click()");run(115);ck('practice room',g.evaluate("!!R_&&R_.prac"));g.wait_for_timeout(150);g.evaluate("$('sheetB').firstChild.click()");run(80);sh('g5');print(g.inner_text('#sheetN'));g.evaluate("$('sheetB').firstChild.click()");run(4);sh('g6')
        fx=None
        for k in ('bat','start','glow','cps','oil','fuel'):
            g.evaluate(f"guy.x=TESTS.{k}[1];guy.z=TESTS.{k}[2]+(TESTS.{k}[2]>0?-1.6:1.6)");run(3);t=g.inner_text('#door');g.evaluate("door()");n=g.inner_text('#sheetN');bad=g.evaluate("n=>CASES.some(c=>c[2]===n)",n);print(k,t,'BAD' if bad else 'ok')
            if bad:g.evaluate("$('sheetB').firstChild.click()");run(6);print(g.inner_text('#sheetT'),'|',g.inner_text('#sheetN')[:200]);ck('solved',g.evaluate("Object.keys(J.prac||{}).length")==1);sh('g7');break
            g.evaluate("$('sheetB').children[1].click()")
        g.evaluate("$('sheetB').children[1].click()");g.wait_for_timeout(200);run(2);ck('back out',g.evaluate("!R_"))
        g.evaluate("S.foot=false;hudMode();guy.v=0")
    if W('radio'):
        g.evaluate("startSound();au.A.resume()");
        for i in range(1,6):g.evaluate("$('radio').click()");run(40);print(g.inner_text('#radiob'),g.inner_text('#goal') if not g.evaluate("$('goal').hidden") else '')
        g.evaluate("car.x=RD.sig.x;car.z=RD.sig.z");run(3);ck('signal found',g.evaluate("J.sig")==1);sh('g8');g.evaluate("$('memory').hidden=true;tune(0);goal(null)")
    if W('nav'):
        print(g.evaluate("""async()=>{window.L=[];const t0=talk;talk=(t,p)=>{L.push([p,t]);return t0(t,p)};const [x,z]=[car.x,car.z];toRoad(x,z,0);await routeTo({n:'T',lat:39.6372,lon:-105.3140});const T=turnsOf(S.route);L.push(T.length);car.v=12;for(let i=0;i<S.route.pts.length-3;i+=2){const p=S.route.pts[i];car.x=p[0];car.z=p[1];S.route.k=i;if(NAV)NAV.at=0;HOOK.tick.forEach(f=>0);const q=HOOK.tick.find(f=>/NAV.T/.test(f.toString()));q(.1)}car.v=0;S.route=S.goal=null;return JSON.stringify(L)}"""))
    if W('camp'):
        g.evaluate("clockOf=()=>Date.parse('2026-12-19T05:00:00Z');skyTick();toRoad(0,0,0);for(let i=0;i<90;i++)blend(.1);makeCamp();S.anim=null;doorA=0;S.foot=true;hudMode();guy.x=camp.x+2;guy.z=camp.z;guy.y=camp.y");run(4);ck('cook shows',g.evaluate("!$('act2').hidden"));g.evaluate("cookMenu()");sh('g9');g.evaluate("$('sheetB').firstChild.click()");run(60);sh('h1');
        for i in range(60):
            run(4)
            if g.evaluate("CK&&CK.d>.75"):break
        sh('h2');g.evaluate("door()");print(g.inner_text('#sheetT'));ck('perfect','perfect' in g.inner_text('#sheetT'));g.evaluate("$('sheet').hidden=true;vsT=0;animals=animals0;beastWait=999");
        for i in range(60):
            run(20)
            if g.evaluate("VS&&VS.st=='stay'"):break
        ck('visitor',g.evaluate("!!VS"),'');g.evaluate("if(VS){S.look=Math.atan2(VS.an.z-guy.z,VS.an.x-guy.x);S.tilt=.12}");run(3);sh('h3');g.evaluate("S.sit=false;camp=null;VS=null")
        # lake
        ok=g.evaluate("""async()=>{const [x,z]=world.xz(-105.3268,39.6296);return [x,z]}""")
        lk=g.evaluate("""()=>{for(const m of world.maps.values())for(const w of m.water||[])if(!w.flow&&(w.box[2]-w.box[0])>60){const cx0=(w.box[0]+w.box[2])/2,cz0=(w.box[1]+w.box[3])/2;for(const p of w.p){const a=Math.atan2(cz0-p[1],cx0-p[0]),x=p[0]-Math.cos(a)*2.5,z=p[1]-Math.sin(a)*2.5;if(world.ready(x,z)&&!world.lakeAt(x,z)&&world.lakeAt(p[0]+Math.cos(a)*8,p[1]+Math.sin(a)*8))return [x,z,a]}}return null}""");print('lake',lk)
        if lk:
            g.evaluate("([x,z,a])=>{clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();for(let i=0;i<90;i++)blend(.1);guy.x=x;guy.z=z;guy.yaw=a;S.look=a;guy.y=world.land(x,z);camNow=null}",lk);g.evaluate(SETTLE);run(12);print(g.inner_text('#door'));g.evaluate("door()");run(30);sh('h4')
            for i in range(80):
                run(4)
                if g.evaluate("FI&&FI.st=='bite'"):break
            g.evaluate("door()");run(3);sh('h5')
            for i in range(200):
                run(2)
                if not g.evaluate("!!FI"):break
                if g.evaluate("FI.st=='reel'&&FI.ten<.45"):g.evaluate("door()")
            print(g.inner_text('#sheetT'));ck('caught',g.evaluate("Object.keys(J.fish).length")==1);sh('h6')
    print('gl',g.evaluate('gl.getError()'));b.close()
