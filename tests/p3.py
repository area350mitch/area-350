import t1
from t1 import *
with sync_playwright() as p:
    b,g=page(p,412,780);g.set_default_timeout(200000);g.evaluate(SETTLE)
    print(g.evaluate("""()=>{const px=new Uint8Array(4),o=[];for(let q=0;q<GX.length;q++){S.gx=q;render(1,.016);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const t=performance.now();for(let i=0;i<3;i++){render(1,.016);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)}o.push([q,Math.round((performance.now()-t)/3),gfx.cv.width])}return JSON.stringify(o)}"""))
    for q in(0,1,4):g.evaluate(f"S.gx={q};render(1,.016)");g.screenshot(path=f'/home/claude/cotest/q{q}.png')
    b.close()
