from t1 import *
with sync_playwright() as p:
    for W,H in((390,780),(780,390)):
        b,g=page(p,W,H);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
        ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;gl.drawElements=gl.drawArrays=()=>{};$('journal').hidden=false;journal('Story')")
        g.get_by_role('button',name='Start',exact=True).click();g.wait_for_function("X1",timeout=60000);s0=ev("[car.x,car.z,S.foot]")
        st=lambda:ev("X1?[S1P[X1.p],+X1.t.toFixed(1),X1.hp|0,X1.got,X1.clk]:['out',CUT&&+CUT.t.toFixed(1)]")
        run=lambda s:ev(f"(()=>{{for(let i=0;i<{int(s*20)}&&X1;i++)s1Tick(.05,0)}})()")
        run(3);print(st());g.click('#sskip');print('skip',st())
        g.mouse.move(*[ev(f"(r=>r.{a}+r.{c}/2)($('sfire').getBoundingClientRect())") for a,c in(('left','width'),('top','height'))]);g.mouse.down();run(6);print('fire held',st(),ev("X1.in.fire"));g.mouse.up();print('up',ev("X1.in.fire"));g.click('#sclk');print('in',ev("X1.clr"));ev("X1.in.clk=1");run(.2);ev("X1.in.clk=0");print('cloak',st())
        for k in('sfire','sclk','pad','sskip'):print(k,ev(f"(r=>[r.left|0,r.top|0,r.right|0,r.bottom|0])($('{k}').getBoundingClientRect())"),end=' ')
        print();ev("X1.in.fire=0");run(148);print('no shooting',st())
        ev("window.N=0;while(X1&&N++<3000)s1Tick(.05,0)");print('after',st());ev("N=0;while(CUT&&N++<900)tick(.05,performance.now()/1000)")
        print('end',ev("[!!CUT,$('sheetT').textContent,$('sheet').hidden,document.body.className,$('spc').hidden,$('cine').hidden,S.foot,J.act,HOOK.realm,SU.xf,SU.force]"),s0,ev("[car.x,car.z,Math.hypot(guy.x-car.x,guy.z-car.z)]"))
        g.click("#sheetB button");ev("door0&&0;for(let i=0;i<10;i++)tick(.05,performance.now()/1000)");print(ev("[$('ui').className,getComputedStyle($('run')).display,getComputedStyle($('skip')).display]"));b.close()
