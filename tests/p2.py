from t1 import *
with sync_playwright() as p:
    b,g=page(p,412,860);g.set_default_timeout(200000)
    print(g.evaluate("window.HN=0,horn.toString().slice(0,60)+' | '+String($('horn').onclick)"))
    print(g.evaluate("""async()=>{gl.drawArrays=()=>{};gl.drawElements=()=>{};const R={};const time=(k,f)=>function(...a){const t=performance.now(),r=f.apply(this,a),d=performance.now()-t;const q=R[k]=R[k]||[0,0,0];q[0]++;q[1]+=d;q[2]=Math.max(q[2],d);return r};
    for(const k of ['stream','land','ground','roadAt','nearestRoad','streetName','bump','wallAt'])world[k]=time('w.'+k,world[k]);render=time('render',render);moreTick=time('moreTick',moreTick);animals=time('animals',animals);traffic=time('traffic',traffic);hud=time('hud',hud);mini=time('mini',mini);shipPiece=time('shipPiece',shipPiece);camera=time('camera',camera);drive=time('drive',drive);
    let nd=0,nt=0,tr=0;const D=gfx.draw.bind(gfx);gfx.draw=m=>{nd++;nt+=(m.idx||m.n||0)/3;D(m)};
    inp.gas=1;S.route=null;const fr=[];for(let i=0;i<300;i++){const t=performance.now();tick(.033,i/30);fr.push(performance.now()-t);if(i%3==0)await new Promise(r=>setTimeout(r,2))}fr.sort((a,b)=>a-b);
    return JSON.stringify({R:Object.fromEntries(Object.entries(R).map(([k,v])=>[k,[v[0]/300,+(v[1]/300).toFixed(2),+v[2].toFixed(1)]])),med:fr[150],p95:fr[285],max:fr[299],draws:nd/300|0,tris:nt/300|0,trees:world.show.reduce((a,t)=>a+(t.trees?(t.trees.idx||t.trees.n)/3:0),0)})}"""));b.close()
