from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.evaluate("$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{}");g.wait_for_function("TK")
    run=lambda n=4,d=.05:g.evaluate(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    g.evaluate("shrink()");run(125);ck('engine floor',abs(g.evaluate("guy.y"))<.01);g.evaluate("leaveRealm()");g.wait_for_timeout(200);run(3)
    # every job type from start to payday
    g.evaluate("loadPeople()");g.wait_for_function("PP");g.evaluate("J.cash=40;J.jobs=0")
    for want in('a lost dog','a food run','a ride','a gas can'):
        g.evaluate("JOB=null;S.foot=true;const p=local(STEP);guy.x=p[0];guy.z=p[2];guy.y=car.y;while(folk.length)freeFolk(folk[0]);window.F=person(2,guy.x+1.5,guy.z,0,{})".replace('const p','var pp').replace('p[0]','pp[0]').replace('p[2]','pp[2]').replace('pp=local','pp=local'))
        ok=g.evaluate("""w=>{const R=Math.random;for(let i=0;i<400;i++){J.lastJob='';offerJob(F);if($('sheetT').textContent.includes(w)){$('sheetB').firstChild.click();return !!JOB}}return false}""",want)
        c0=g.evaluate("J.cash")
        for i in range(9):
            st=g.evaluate("JOB?JOB.step:-1")
            if st<0:break
            g.evaluate("""()=>{const q=JOB.steps[JOB.step];if(q.seat){for(const f of folk.slice())if(f===JOB.ride)freeFolk(f);S.foot=false;hudMode();return}if(q.dog){S.foot=true;guy.x=JOB.D.x;guy.z=JOB.D.z;return}const [x,z]=world.xz(q.go.lon,q.go.lat);if(S.foot){guy.x=x;guy.z=z}else{car.x=x;car.z=z;car.v=0}}""");run(2)
        ck(want,ok and g.evaluate("!JOB") and g.evaluate("J.cash")>c0,g.evaluate("JSON.stringify([JOB&&JOB.step,J.cash])"));g.evaluate("$('sheetB').firstChild?.click()");g.evaluate("$('sheet').hidden=true;toRoad(0,0,0);S.foot=false;hudMode()")
    ck('help chapter',g.evaluate("!!ST.help"))
    g.evaluate("$('memory').hidden=true;$('sheet').hidden=true;J.fuel=.3;const f9=poisNear(1e4,isFuel)[0];car.x=f9.p[0]+15;car.z=f9.p[1];car.v=0");run(3);print(g.inner_text('#door'));g.evaluate("door()");ck('fuel',g.evaluate("J.fuel")==1)
    g.evaluate("window.gp=0;goPass(['Test Pass',39.6405,-105.3255,8500,'x']).then(()=>gp=1,e=>gp=String(e.stack))");g.wait_for_function("gp",timeout=120000);print(g.evaluate("[gp,!!CLIMB,$('toast').textContent,S.ready,[...world.maps.values()].filter(m=>m.ready).length]"));g.evaluate(SETTLE);run(4);print(g.inner_text('#goal'));g.screenshot(path='n_pass.png')
    g.evaluate("car.x=CLIMB.x;car.z=CLIMB.z");run(3);ck('summit',g.evaluate("!!ST.pass"));g.evaluate("$('memory').hidden=true")
    # launch finale and flying
    g.evaluate("for(const k of ['wake','ufo','mine','dino','gold','future'])ST[k]='x';launch()");run(120);g.screenshot(path='n_l0.png');run(200);run(200);ck('launch',g.evaluate("!!ST.launch&&!CUT"),g.evaluate("JSON.stringify(ST)"));g.evaluate("$('sheet').hidden=true;$('memory').hidden=true")
    g.evaluate("flyMode()");run(5);g.evaluate("$('flyu').dispatchEvent(new PointerEvent('pointerdown',{pointerId:1}))") if 0 else None;g.evaluate("keys.w=1");run(50);g.screenshot(path='n_l1.png');print('fly',g.evaluate("[S.fly,S.alt,car.v]"));g.evaluate("keys.w=0;flyMode()");run(40);ck('landed',not g.evaluate("S.fly"))
    # saved progress survives a reload
    j=g.evaluate("saveJ(),JSON.stringify([Object.keys(J.story).length,J.cash,J.jobs])");g.reload();g.wait_for_function('S.ready',timeout=90000);ck('kept',g.evaluate("JSON.stringify([Object.keys(J.story).length,J.cash,J.jobs])")==j,j);print('gl',g.evaluate('gl.getError()'));b.close()
