# builds engine.js from the Area 350 code: maths, drawing, and the truck. Only outside shapes are kept; no notes, records or home.
import re
s=open('/home/claude/pv/camper.js').read()
a=s.index("const V = {");b=s.index("/* WORLD: turns the GEO data");e=s[a:b]
t=s[s.index("const TIMES = {"):s.index("const XRAY = ")]
ar=s[s.index("function treeArt()"):s.index("function render(time)")]
def rep(x,y):
    global e
    assert e.count(x)==1,(e.count(x),x[:80]);e=e.replace(x,y)
i=e.index("vec3 photo(vec2 p,float dist){");j=e.index("float g=dot(c",i)
e=e[:i]+"vec3 photo(vec2 p,float dist){ vec3 c=texture(uPhoto,(lp.xz/uTS)).rgb;\n        "+e[j:]
rep("uniform sampler2D uFar,uNear,uTree; uniform vec4 uFB,uNB;","uniform sampler2D uPhoto,uTree; uniform float uTS;")
e=e.replace("&&uNB.z>1.","")
rep("const at = (b, u, a) =>","const at = (b, u, a) =>")
i=e.index("float lit=0.; if(uWin>0.");j=e.index("if(uMode==2)",i)
e=e[:i]+'''float lit=0.; float tall=length(nn)-10.; // walls carry their height above the ground in the length of their direction arrow
        if(uWin>0.&&tall>-1.){ vec2 t=normalize(vec2(-nn.z,nn.x)); float a=dot(lp.xz,t), far=smoothstep(260.,70.,dist); vec2 id=vec2(floor(a/3.3),floor(tall/2.9)), q=vec2((fract(a/3.3)-.5)*3.3,(fract(tall/2.9)-.5)*2.9); float r=h21(id+floor(normalize(nn.xz)*3.));
          base*=mix(1.,.9+.1*smoothstep(.0,.12,fract(tall*5.)),far*smoothstep(60.,15.,dist)); base*=.93+.1*vn(vec2(a*1.7,tall*1.1)); base*=.72+.28*smoothstep(0.,.7,tall);
          if(r>.3&&tall>.5){ vec2 hw=vec2(r>.75?.95:.6,.68), k=abs(q-vec2(0.,.12))-hw; float m=max(k.x,k.y); float w=fwidth(m)+.005; float fr=smoothstep(.11+w,.11-w,m), gl=smoothstep(w,-w,m)*(1.-smoothstep(.035+w,.035-w,abs(abs(q.x)-(r>.75?0.:9.)))); base=mix(base,vec3(.72,.7,.66),fr*.85); vec3 rf=sky(normalize(vec3(reflect(-v,n).x,.25,reflect(-v,n).z))); base=mix(base,vec3(.015,.02,.028)+rf*rf*.16,gl); lit=gl*step(.45,fract(r*37.))*uHead; } }
        '''+e[j:]
rep("alb*=mix(1.,.8+.4*h21(floor(p*28.)),k*.8);","alb*=mix(1.,.93+.14*h21(floor(p*42.)),smoothstep(25.,3.,dist)); alb*=.96+.08*vn(p*vec2(1.3,1.1)+3.);")
rep('float h21(vec2 p){p=fract','float h21(vec2 p){p=mod(p,1024.);p=fract')
# outside parts only, with no words
import subprocess,json
js="const P="+s[s.index("const PARTS = [")+len("const PARTS = "):s.index("const FURNITURE = [")].rsplit('];',1)[0]+"];console.log(JSON.stringify(P.filter(p=>p.ext).map(({id,sys,box,cyl,wheels,ext})=>({id,sys,box,cyl,wheels,ext}))))"
open('/tmp/p.js','w').write(js);P=subprocess.run(['node','/tmp/p.js'],capture_output=True,text=True);assert P.returncode==0,P.stderr[:600]
sysj="const SYSTEMS = new Proxy({}, { get: () => ({ c: '#9aa0aa' }) }), FURNITURE = [];"
open('engine.js','w').write("/* ENGINE: maths, drawing and the truck's outside shape. The truck's cab and chassis sizes are stand-ins until measured. */\n"+sysj+"\nconst PARTS = "+P.stdout.strip()+";\n"+e+t+ar)
print(len(e),P.stdout[:300])
