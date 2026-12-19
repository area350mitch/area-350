import sys,time
from t1 import *
W,H=(int(sys.argv[1]),int(sys.argv[2]));want=sys.argv[3:]
with sync_playwright() as p:
    b,g=page(p,W,H);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("setInterval=()=>0;window.RT=setTimeout;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};clockOf=()=>Date.parse('2026-12-19T00:10:00Z');skyTick();WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;for(let i=0;i<90;i++)blend(.1);S.gx=1")
    ev("scene1()");g.wait_for_function("X1",timeout=60000);ev("setTimeout=()=>0");g.add_style_tag(content='#white{display:none!important}')
    ev(open('/home/claude/cotest/bot.js').read())
    def st(k):ev(f"X1.p=S1P.indexOf('{k}');s1Start();white(0)")
    def go(t,d=.05,extra=''):ev(f"(()=>{{const A=gl.drawElements,B=gl.drawArrays;gl.drawElements=gl.drawArrays=()=>{{}};while(X1&&X1.t<{t}-.11){{s1Tick({d},0);{extra}}}gl.drawElements=A;gl.drawArrays=B;delete gl.drawElements;delete gl.drawArrays;s1Tick({d},0);s1Tick({d},0)}})()")
    for w in want:
        k,t=w.split(':');t=float(t)
        if k=='land':
            if not ev("!!CUT"):ev("X1&&s1Land()")
            ev(f"(()=>{{const r=render;render=()=>{{}};while(CUT&&CUT.t<{t}-.11)tick(.05,performance.now()/1000);render=r;tick(.05,1);tick(.05,1)}})()");g.screenshot(path=f'/home/claude/cotest/s1_{k}_{t:g}.png');print(w,ev("[gl.getError(),CUT&&CUT.t,$('cap').textContent,$('sheet').hidden]"),flush=True);continue
        if ev("X1?S1P[X1.p]:''")!=k or ev("X1.t")>t:st(k)
        go(t,.05,"if(S1P[X1.p]=='fight'){BOT(1);X1.hp=Math.max(X1.hp,window.HP||60)}");g.screenshot(path=f'/home/claude/cotest/s1_{k}_{t:g}.png');print(w,ev("[gl.getError(),X1&&X1.got,X1&&X1.hp,$('cap').textContent]"),flush=True)
    b.close()
