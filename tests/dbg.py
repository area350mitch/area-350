from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    ev("$('sheet').hidden=true;J.askedSpark=1;J.act={base:1,clue1:1,rd:3,rdP:1};J.parts=[];S.gx=1;0");g.wait_for_timeout(3000)
    for i in range(3):
        print(ev("(()=>{const m=me(),o={};for(let n=0;n<200;n++){const r=600+Math.random()*700,h=Math.random()*6.283,x=m.x+Math.cos(h)*r,z=m.z+Math.sin(h)*r;let k=!world.ready(x,z)?'nr':world.lakeAt(x,z)?'lake':world.wallAt(x,z,30)?'wall':!world.nearestRoad(x,z,300)?'noroad':'ok';o[k]=(o[k]||0)+1}return [o,!!facPlace(),!!J.act.fac]})()"));g.wait_for_timeout(1500)
    b.close()
