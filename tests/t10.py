from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
with sync_playwright() as p:
    b,g=page(p,412,860);g.evaluate(SETTLE);T="for(let i=0;i<4;i++)tick(.016,1);";i=[0]
    def sh():i[0]+=1;g.screenshot(path=f'/home/claude/cotest/r{i[0]}.png')
    g.evaluate("$('sheet').hidden=true;keep.set('how',1);$('toast').hidden=true");g.evaluate("car.steer=.35;nextView();"+T);ck('view goes to driver first',g.evaluate('S.cam')==2);sh()
    g.evaluate("goInside(true);"+T);ck('in back',g.evaluate('S.inside'));sh()
    g.evaluate("$('toast').hidden=true;for(let i=0;i<200;i++){inp.y=-1;S.look=car.yaw+Math.PI;walkIn(1/60)}inp.y=0;"+T);ck('bed stops him',100<g.evaluate('toI(S.room.x)')<112,g.evaluate('toI(S.room.x)'));ck('sleep offered',g.inner_text('#door')=='Go to sleep',g.inner_text('#door'));sh()
    g.evaluate("S.eyes=true;S.look=car.yaw+Math.PI;S.room.x=inX(45);"+T);sh();g.evaluate("S.look=car.yaw+Math.PI+.9;S.room.x=inX(30);"+T);sh()
    g.evaluate("S.eyes=false;S.room={x:inX(97),z:inZ(62)};"+T);ck('outside offered',g.inner_text('#door')=='Go outside',g.inner_text('#door'));g.evaluate("door();S.look=guy.yaw+Math.PI;"+T);ck('out by the door',g.evaluate('nearRv()')<2.1 and g.inner_text('#door')=='Go inside',g.inner_text('#door'));sh()
    for k in ('ranger','gray','neon'):
        g.evaluate(f"look='{k}';S.look=guy.yaw+2.6;S.tilt=.1;camNow=null;"+T);sh()
    g.evaluate("look='mechanic';makeCamp();for(let i=0;i<90;i++)blend(.1);"+T);ck('fire offered',g.inner_text('#door')=='Sit by the fire',g.inner_text('#door'));g.evaluate("door();"+T);ck('sits',g.evaluate('S.sit'));g.evaluate("$('toast').hidden=true");sh()
    g.evaluate("door();journal('Quests')");ck('quest help','walk into the light' in g.inner_text('#jbody'));sh();g.evaluate("$('journal').hidden=true;"+T);n=g.evaluate("herd.length");g.evaluate("S.time='day';callAnimal(3)");ck('animals come',g.evaluate('herd.length')>=n+3 or 'No open' in g.inner_text('#toast'),g.inner_text('#toast'));
    ck('fits',g.evaluate('document.documentElement.scrollWidth')<=412);sh();b.close()
