from t1 import *
with sync_playwright() as p:
    b,g=page(p,200,200);ev=g.evaluate;g.wait_for_function("SU&&MOV.c")
    for c,u in(('getup',0),('getup',.3),('sleep',.45),('walk',0),('ready',0)):
        print(c,u,ev("""([k,u])=>{const a=MOV.at(k,u,MOV.new());solve(SRIG,a,{});const O=new Float32Array(SU.h.bones*12);for(let i=0;i<SU.h.bones;i++)boneM(SRIG,SRIG.b[i],O,i*12);const {bi,bw}=SU.A;let lo=9,lb=0;for(let i=0;i<SU.h.n;i++){let y=0;for(let j=0;j<3;j++){const z=bi[i*3+j]*12,w=bw[i*3+j]/255;y+=w*(O[z+1]*SU.P[i*3]+O[z+4]*SU.P[i*3+1]+O[z+7]*SU.P[i*3+2]+O[z+10])}if(y<lo){lo=y;lb=SRIG.n[0]?bi[i*3]:0}}let q=SRIG.low.map(([i,x,y,z,r])=>[r,+(SRIG.P[i][1]+qVec(SRIG.W[i],[x,y,z])[1]-r).toFixed(2)]);return JSON.stringify([lo,lb,SRIG.up,a.h,SRIG.P[0],q.map(x=>x[1])])}""",[c,u]))
    b.close()
