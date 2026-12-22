from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    print(ev("""(()=>{const m=me(),o={};for(const r of [300,600,900,1200,1600])for(let h=0;h<6.28;h+=.5){const x=m.x+Math.cos(h)*r,z=m.z+Math.sin(h)*r;const k=r+':'+(world.ready(x,z)?'R':'-')+(world.wallAt(x,z,30)?'W':'')+(world.lakeAt(x,z)?'L':'');o[k]=(o[k]||0)+1}return [JSON.stringify(o),busyTown(),1,R_,Y,S.ready]})()"""))
    b.close()
