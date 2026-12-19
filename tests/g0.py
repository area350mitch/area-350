import sys
from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate;ev("setInterval=()=>0;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};clockOf=()=>Date.parse('2026-08-18T19:00:00Z');skyTick();WX.kind='clear';realWeather=()=>{};animals=()=>{};mibT=slideT=copW=ckT=1e9;for(let i=0;i<90;i++)blend(.1);S.foot=false;hudMode();toRoad(0,0,0);car.v=12;CR.on=0")
    run=lambda n=4,d=.05:ev(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    for w,h in [(390,780),(412,700),(360,600),(780,360)]:
        g.set_viewport_size(dict(width=w,height=h));ev("car.v=12");run(4);ev("cruise.hidden=boost.hidden=false;lowg.hidden=false;white(0);$('toast').hidden=true");g.screenshot(path=f'/home/claude/cotest/n_K{w}.png')
        print(w,h,ev("""(()=>{const I=['menub','viewb','auto','photq','lampb','horn','radio','dial','pad','gas','brake','door','fuel','next','qchip','mini','goal',...[...document.querySelectorAll('#ui>button')].map(e=>e.id)],R=[...new Set(I)].map(i=>[i,$(i)]).filter(q=>q[1]&&q[1].offsetParent!==null||q[1]&&getComputedStyle(q[1]).position=='fixed'&&!q[1].hidden).map(([i,e])=>[i,e.getBoundingClientRect()]).filter(q=>q[1].width>1),o=[];for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const a=R[i][1],b=R[j][1];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)o.push(R[i][0]+'x'+R[j][0])}return o.join(' ')||'no overlap'})()"""))
    b.close()
