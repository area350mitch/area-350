from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,760);ev=g.evaluate;g.wait_for_function("SU");g.mouse.click(200,300);ev("S.sound=true;startSound();0");time.sleep(1)
    ev("$('sheet').hidden=true;GD=null;J.tours={asked:1};J.askedSpark=1;scene1(1);0");g.wait_for_function("X1",timeout=60000);time.sleep(3)
    print(ev("JSON.stringify([!!au,au&&au.A.state,!!SFX.b,SFX.b&&SFX.b.duration])"));print(ev("(()=>{let n=0;const o=au.A.createBufferSource.bind(au.A);au.A.createBufferSource=()=>{n++;return o()};for(const k of['laser','foe','blast','missile','small','big','huge','shield','ding'])SFX.play(k,.1);zap(1500,260,.1,.05);boom(1,600,2.4);return n})()"));b.close()
