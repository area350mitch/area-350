from t1 import *
with sync_playwright() as p:
    b,g=page(p,300,300);ev=g.evaluate;g.wait_for_function("SU")
    print(ev("""(()=>{const o=[];const S0=[-.2,1.46,-.04],E=[-.48,1.43,-.02],W=[-.745,1.425,-.005];const bins={};for(let i=0;i<SU.h.n;i++){const p=[SU.P[i*3],SU.P[i*3+1],SU.P[i*3+2]];if(p[0]>-.15||p[1]<1.1)continue;const k=Math.round(p[0]*-25);(bins[k]=bins[k]||[]).push(p)}for(const k in bins){const b=bins[k],y=b.map(p=>p[1]).sort((a,b)=>a-b),z=b.map(p=>p[2]).sort((a,b)=>a-b),q=(a,f)=>a[Math.floor((a.length-1)*f)].toFixed(3);o.push([(-k/25).toFixed(2),b.length,'y',q(y,0),q(y,.1),q(y,.9),q(y,1),'z',q(z,0),q(z,.1),q(z,.9),q(z,1)].join(' '))}return o.sort().join('\\n')})()"""));b.close()
