from t1 import *
with sync_playwright() as p:
    b,g=page(p,1000,640);g.evaluate(SETTLE);sh=lambda n:g.screenshot(path=f'/home/claude/cotest/n{n}.png')
    g.evaluate("""()=>{const a=car.yaw;herd.length=0;const ks=['elk','moose','bear','bighorn','bison','muledeer','pronghorn','goat','fox','coyote','lion','jackalope','bigfoot','snowman'];ks.forEach((k,i)=>{const f=19+(i>6?-6:0),s=((i%7)-3)*3.1;herd.push({k,x:car.x+Math.cos(a)*f-Math.sin(a)*s,z:car.z+Math.sin(a)*f+Math.cos(a)*s,y:0,yaw:a+(i>11?3.14:1.4),v:0,t:99,go:false,run:0,st:.6,s:0})});for(const h of herd)h.y=world.ground(h.x,h.z,car.y);door();guy.x=car.x+Math.cos(a)*8;guy.z=car.z+Math.sin(a)*8;guy.y=world.ground(guy.x,guy.z);S.look=a;S.tilt=.25;camNow=null;animals=()=>{};$('toast').hidden=true;drawGuy=()=>{};for(let i=0;i<3;i++)render(1,.016)}""");sh(1)
    g.evaluate("herd.length=0;guy.x=car.x;guy.z=car.z+2;door();makeCamp();for(let i=0;i<90;i++)blend(.1);$('toast').hidden=true;for(let i=0;i<3;i++)tick(.016,2)");sh(2)
