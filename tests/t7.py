from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
with sync_playwright() as p:
    b,g=page(p,412,860);print(g.evaluate(SETTLE));sh=lambda n:g.screenshot(path=f'/home/claude/cotest/m{n}.png')
    ck('truck shape loaded',g.evaluate('!!rig'));sh(1)
    g.evaluate("S.look=2.4;camNow=null;tick(.016,1)");sh(2)
    g.evaluate("S.look=0;S.cam=2;tick(.016,1)");sh(3);g.evaluate("S.cam=0;camNow=null")
    g.evaluate("""()=>{const a=car.yaw;herd.length=0;const ks=['elk','moose','bear','bighorn','bison','muledeer','pronghorn','fox','jackalope','bigfoot'];ks.forEach((k,i)=>{const f=26+(i>4?6:0),s=((i%5)-2)*4.4;herd.push({k,x:car.x+Math.cos(a)*f-Math.sin(a)*s,z:car.z+Math.sin(a)*f+Math.cos(a)*s,y:0,yaw:a+1.4,v:0,t:99,go:false,run:0,st:.6,s:0})});for(const h of herd)h.y=world.land(h.x,h.z);S.foot=false;door();guy.x=car.x+Math.cos(a)*15;guy.z=car.z+Math.sin(a)*15;guy.y=world.ground(guy.x,guy.z);guy.yaw=a;S.look=a;S.tilt=.12;camNow=null;animals=()=>{};render(1,.016)}""");g.evaluate("for(let i=0;i<3;i++)render(1,.016)");sh(4)
    g.evaluate("photo()");g.wait_for_timeout(300);ck('photo fills journal',g.evaluate("Object.keys(J.beasts).length")>4,g.evaluate("JSON.stringify(J.beasts)"));sh(5);g.evaluate("$('shot').hidden=true;herd.length=0")
    g.evaluate("door()");g.evaluate("makeCamp();for(let i=0;i<90;i++)blend(.1);S.tilt=.2;camNow=null;for(let i=0;i<3;i++)tick(.016,2)");ck('camp made',g.evaluate('!!camp'));sh(6)
    g.evaluate("makeCamp();S.time='day';WX.kind='snow';for(let i=0;i<90;i++)blend(.1);for(let i=0;i<6;i++)tick(.03,3)");sh(7)
    g.evaluate("WX.kind='clear';labels();$('menu').hidden=false");sh(8);g.evaluate("$('menu').hidden=true;journal('Ship')");sh(9);g.evaluate("journal('Stamps')");ck('stamp for Evergreen',g.evaluate("!!J.stamps['Evergreen, CO']"),g.evaluate("Object.keys(J.stamps).join()"))
    for t in ('Today','Creatures','Camps','Trips'):g.evaluate(f"journal('{t}')");ck(t,len(g.inner_text('#jbody'))>20)
    g.evaluate("$('journal').hidden=true;sheet('x',[['a',()=>{}]]);$('sheet').hidden=true;memory('Test','words',false)");ck('memory',g.is_visible('#memory'));g.evaluate("$('memory').hidden=true")
    for w in (360,412):
        g.set_viewport_size({'width':w,'height':760});ck(f'no overflow {w}',g.evaluate('document.documentElement.scrollWidth')<=w)
    b.close()
