from t1 import *
with sync_playwright() as p:
    b,g=page(p,860,400);ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;keep.set('how',1);$('menu').hidden=true;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;S.gx=2;CRASH.lon=-105.3475;CRASH.lat=39.6465;0")
    SK="()=>{const q=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()=='Skip'&&b.offsetParent);q&&q.click();for(let i=0;i<6;i++)tick(1/30,performance.now()/1000)}"
    def until(js,lim=60,sk=1):
        t=time.time()
        while time.time()-t<lim:
            ev(SK)
            if ev(js):return print('PASS',js,flush=True)
        print('FAIL',js,ev("JSON.stringify([Y&&Y.k,!!CUT])"),flush=True)
    ev("scene2()");until("Y&&Y.k=='sneak'");g.screenshot(path='ld0.png');ev("startTruck()");until("Y&&Y.k=='key'");g.screenshot(path='ld1.png');ev("Y&&(Y=null);scene4(true)");until("Y&&Y.k=='chase'");g.screenshot(path='ld2.png');ev("Y.t=200");until("!$('sheet').hidden");g.screenshot(path='ld3.png');b.close()
