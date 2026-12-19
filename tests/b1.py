from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
with sync_playwright() as p:
    b,g=page(p,390,780);print(g.evaluate(SETTLE));g.evaluate("$('sheet').hidden=true;clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{}")
    R="(n=30,d=.05)=>{let t=performance.now()/1000;for(let i=0;i<n;i++)tick(d,t+i*d)}"
    def run(n=30,d=.05):g.evaluate(f"({R})({n},{d})")
    def sh(n):g.evaluate("$('toast').hidden=true");g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    g.evaluate("loadPeople()");g.wait_for_function("PP",timeout=30000)
    run(20);ck('pois',g.evaluate("poisNear(1e4).length")>10,g.evaluate("poisNear(1e4).length"));sh('town');print('tags',g.evaluate("TAGS.filter(b=>!b.hidden).map(b=>b.innerText)"),'folk',g.evaluate("folk.length"))
    g.evaluate("placeCard(poisNear(1e4,isFood)[0])");g.wait_for_timeout(600);sh('card');g.evaluate("$('place').hidden=true")
    g.evaluate("door()");
    for i in range(6):
        run(4,.07)
        if i in(0,2,4):sh(f'out{i}')
    ck('out',g.evaluate("S.foot&&!S.anim"),g.evaluate("JSON.stringify(S.anim)"))
    g.evaluate("const f=person(4,guy.x+Math.cos(S.look)*3,guy.z+Math.sin(S.look)*3,S.look+Math.PI,{});person(0,guy.x+Math.cos(S.look+.5)*4,guy.z+Math.sin(S.look+.5)*4,S.look+2,{});f.talk=f.talkTo=true");run(20);sh('people');ck('talk offered',g.inner_text('#door').startswith('Talk'),g.inner_text('#door'))
    g.evaluate("offerJob(folk[folk.length-2])");sh('job');g.evaluate("$('sheetB').firstChild.click()");run(5);ck('job on',g.evaluate("!!JOB"))
    print(g.evaluate("JOB&&JOB.n"),g.inner_text('#goal'))
    g.evaluate("()=>{const o=JOB;JOB=null;S.route=null;goal(null)}")
    g.evaluate("guy.x=local(STEP)[0];guy.z=local(STEP)[2];door0()")
    for i in range(7):
        run(4,.07)
        if i in(1,3):sh(f'in{i}')
    ck('in',g.evaluate("!S.foot&&!S.anim"))
    g.evaluate("$('menu').hidden=false");sh('menu');g.evaluate("adv()");sh('adv');g.evaluate("$('sheet').hidden=true")
    # snow
    g.evaluate("FX.wxSet=true;SKY.depth=.3;FX.snow=1;WX.kind='snow';S.cam=0;for(let i=0;i<60;i++)blend(.1)");run(5);sh('snow');g.evaluate("S.cam=2;camNow=null");run(20);sh('wipe');g.evaluate("SKY.depth=0;FX.snow=0;WX.kind='clear';S.cam=0;for(let i=0;i<60;i++)blend(.1)")
    print('gl',g.evaluate('gl.getError()'));b.close()
