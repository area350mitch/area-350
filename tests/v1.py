from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate("startSound();au.A.resume();voiceStart()")
    g.evaluate("window.PK=0;{const an=au.A.createAnalyser();window.AN=an;window.D=new Float32Array(2048)}")
    g.evaluate("talk('Bear on the right. Stay in the truck.',3)")
    for i in range(16):
        g.wait_for_timeout(3000);r=g.evaluate("JSON.stringify(TV,(k,v)=>v instanceof Worker||v instanceof AudioNode?'['+v.constructor.name+']':v&&v.length>200?v.length:v).slice(0,300)");print(r)
    b.close()
