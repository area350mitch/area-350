from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,760);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};S.gx=1;J.camps=[{la:39.6465,lo:-105.3475,where:'x',n:1}];0")
    ev('scene2()');g.wait_for_function("CUT",timeout=90000);time.sleep(.5)
    ev("(()=>{const r=render;render=()=>{};while(CUT.t<23)tick(.05,performance.now()/1000);render=r})()")
    M="()=>{const px=new Uint8Array(4);const T=[];for(let i=0;i<9;i++){const t=performance.now();render(1+i*.03,.03);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);T.push(performance.now()-t)}T.sort((a,b)=>a-b);return T[4]|0}"
    print('FILM',ev(M));ev("endFilm()");print('PLAY',ev(M));ev("typeof y0=='function'&&y0(false)");ev("for(let i=0;i<5;i++)tick(.05,1)");print('DAY',ev(M));b.close()
