from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;setInterval=()=>0;gl.drawElements=gl.drawArrays=()=>{};blast=()=>{};boom=zap=tone=()=>{}");ev("scene1()");g.wait_for_function("X1",timeout=60000);ev(open('/home/claude/cotest/bot.js').read());ev("SPC.ship=SPC.begin=SPC.end=SPC.guy=()=>{};SPC.glow=SPC.beam=SPC.ring=SPC.bolt=SPC.hull=SPC.ready=()=>{};SPC.c=lookCam([-9,0,0],[0,0,0]);setTimeout=()=>0;missionFailed=()=>{}")
    for sk in(1,.5,0):
        print(sk,ev("""sk=>{const R=[];for(let n=0;n<12;n++){X1.p=1;s1Start();let N=0;while(X1.p==1&&!X1.dead&&N++<2000){BOT(sk);s1Tick(1/20,0)}R.push(X1.p==1?Math.round(X1.t):'WIN'+Math.round(X1.hp)+'/'+X1.got)}return R.join(' ')}""",sk),flush=True)
    b.close()
