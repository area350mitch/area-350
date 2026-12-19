from t1 import *
with sync_playwright() as p:
    b,g=page(p,412,860)
    g.evaluate("keep.set('how',1);$('sheet').hidden=true")
    print(g.evaluate("""async()=>{const R={};const wrap=(o,k,n)=>{const f=o[k];R[n]=[0,0,0];o[k]=function(...a){const t=performance.now(),r=f.apply(this,a),d=performance.now()-t;R[n][0]++;R[n][1]+=d;R[n][2]=Math.max(R[n][2],d);return r}};
    wrap(world,'stream','stream');const G={};for(const k of ['render','moreTick','animals','traffic','drive','hud','mini','drawTruck','drawBeasts','drawOthers','shipPiece','stamps','distances','soundTick','placeGarage']){try{const f=eval(k);G[k]=f}catch{}}
    for(const k in G){R[k]=[0,0,0];const f=G[k];const w=function(...a){const t=performance.now(),r=f.apply(this,a),d=performance.now()-t;R[k][0]++;R[k][1]+=d;R[k][2]=Math.max(R[k][2],d);return r};try{eval(k+'=w')}catch(e){}}
    const D=gfx.draw.bind(gfx);let nd=0,nt=0;gfx.draw=m=>{nd++;nt+=(m.idx||m.n||0)/3;D(m)};
    inp.gas=1;let long=0;for(let i=0;i<240;i++){const t=performance.now();tick(.033,i/30);const d=performance.now()-t;if(d>20)long++;if(i%4==0)await new Promise(r=>setTimeout(r,4))}
    return JSON.stringify({R:Object.fromEntries(Object.entries(R).map(([k,v])=>[k,[v[0],+(v[1]/240).toFixed(2),+v[2].toFixed(1)]])),draws:nd/240|0,tris:nt/240|0,long,herd:herd.length,res:[gfx.cv.width,gfx.cv.height],sm:gfx.sm})}"""))
    b.close()
