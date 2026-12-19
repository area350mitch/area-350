from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x,flush=True)
for (w,h) in ((412,860),(860,400)):
  with sync_playwright() as p:
    b,g=page(p,w,h);ev=g.evaluate
    ev("$('sheet').hidden=true;GD=null;keep.set('how',1);$('menu').hidden=true;J.tours={asked:1,engine:1,time:1};J.askedSpark=1;delete J.act;S.gx=1;CRASH.lon=-105.3475;CRASH.lat=39.6465;0")
    run="n=>{for(let i=0;i<n;i++)tick(1/30,performance.now()/1000);return JSON.stringify([X1&&S1P[X1.p],Y&&Y.k,!!CUT,J.act])}"
    SK="window.SKN=(window.SKN||0)+1;if(SKN%12==0){const q=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()=='Skip'&&b.offsetParent);q&&q.click()}"
    ev("scene1()");g.wait_for_function('X1',timeout=90000)
    def until(js,why,lim=150,pre=''):
        t=time.time()
        while time.time()-t<lim:
            if pre:ev(pre)
            ev(run,6)
            if ev(js):ck(f'{w} {why}',1);return True
            time.sleep(.02)
        ck(f'{w} {why}',0,ev(run,0));g.screenshot(path=f'ch{w}_{why[:6]}.png');return False
    k=f'ch{w}_';shot=lambda n:g.screenshot(path=k+n+'.png')
    until("X1&&S1P[X1.p]=='fight'",'fight starts');shot('1')
    until("!X1||S1P[X1.p]!='fight'",'fight over',300,"X1&&(X1.hp=100,X1.t=Math.max(X1.t,X1.t+1))")
    until("CUT&&!X1",'scene 2 film on its own',200,SK);
    until("Y&&Y.k=='sneak'",'sneak starts',200,SK);shot('2')
    ev("(()=>{const p=at4?null:0})();guy.x=car.x-Math.sin(car.yaw)*-2;guy.z=car.z+Math.cos(car.yaw)*-2;Y.see=0;0");ev(run,3);shot('3')
    print(ev("JSON.stringify(Object.keys(Y))"),g.inner_text('#door'));ev("startTruck()")
    until("Y&&Y.k=='key'",'key');shot('4')
    until("Y&&Y.k=='flee'",'drives off',60,"Y&&Y.k=='key'&&!Y.crank&&$('skey').dispatchEvent(new PointerEvent('pointerdown'))");shot('5')
    until("CUT||Y&&Y.k!='flee'",'government comes',200,"inp.gas=.3;Y&&Y.k=='flee'&&(Y.t+=1)")
    until("Y&&Y.k=='chase'",'chase',200,SK);shot('6')
    until("CUT||!Y||Y.k!='chase'",'chase ends',200,"Y&&Y.k=='chase'&&(Y.hp=100,Y.box=0,Y.t+=2)")
    until("!$('sheet').hidden&&!Y",'you got away',200,SK);shot('7');print(g.inner_text('#sheet')[:80],ev("JSON.stringify(J.act)"));ev("$('sheet').hidden=true;journal('Story')");shot('8');b.close()
