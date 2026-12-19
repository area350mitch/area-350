s=open('g.cpp').read()
a=s.index("int K; enum");a2=s.index("static inline V arc(");a3=s.index("static F fist(V p)");a4=s.index("// curved armor plate");b4=s.index("static V N(V p)");b5=s.index("V orbC(V n,V v)");b6=s.index("V shade(V o,V d,int dep)");
prim=s[:a];arcoct=s[a2:s.index("V OC(")] if False else "static inline V arc(F x,F a,F r){return V(x,cosf(a)*r,sinf(a)*r);}\n"
out=prim+"""int K,MODE=0; enum M{SUIT,METAL,DARKM,GOLD,GLOW,ORB,CRY,GEM};struct Q{F d;int m;F g;};static inline void A(Q&h,F d,int m,F g=0){if(d<h.d){h.d=d;h.m=m;h.g=g;}}
V OC(.40f,.36f,0);F OR=.19f;
"""+arcoct+s[a3:a4]+r"""
static V fibo(int i,int n){F y=1-2*(i+.5f)/n,a=i*2.39996f,r=sqrtf(1-y*y);return V(cosf(a)*r,y,sinf(a)*r);}
struct C{V a,u,v,w;F L,r,t,h;};vector<C> CS;const int GN=52;
static void add(V a,V b,F r,F tip,F hue,F roll){C c;c.a=a;c.L=len(b-a);c.u=(b-a)*(1/c.L);V up=fabsf(c.u.y)>.9f?V(1,0,0):V(0,1,0);V w=nor(cross(c.u,up)),v=cross(w,c.u);c.v=v*cosf(roll)+w*sinf(roll);c.w=w*cosf(roll)-v*sinf(roll);c.r=r;c.t=tip;c.h=hue;CS.push_back(c);}
static void crystals(Q&h,V p){for(const C&c:CS){V q=p-c.a;F x=dot(q,c.u);F far=len(q-c.u*cl(x,0,c.L))-c.r*1.2f;if(far>h.d)continue;F y=fabsf(dot(q,c.v)),z=dot(q,c.w);F s=mx(y,mx(fabsf(y*.5f+z*.866f),fabsf(y*.5f-z*.866f)));F tl=c.r*c.t,ph=dot(q,c.v)*.35f;F e=s-c.r*(.82f+.18f*cl(x/c.L*2));F tp=(s-(c.L-x+ph*.0f)*(c.r/tl))*(tl/sqrtf(tl*tl+c.r*c.r));A(h,mx(mx(e,tp),-x)*.92f,CRY,c.h);}}
static F gem(V p,F R){F d=-1e9;for(int i=0;i<GN;i++)d=mx(d,dot(p,fibo(i,GN)));return d-R;}
static void build(){CS.clear();if(MODE){int n=K==6?70:K==3?9:0;if(K==4)n=0;for(int i=0;i<n;i++){V c=fibo(i,n);if(K==6)add(c*.36f,c*(.47f+.05f*hs(i,3)),.055f+.015f*hs(i,4),1.1f,hs(i,8),hs(i,2)*6);else add(c*.36f,c*(.60f+.10f*hs(i,3)),.075f,1.8f,i/9.f,hs(i,2)*6);}return;}
 int n=K==3?13:K==6?120:K==5?34:38;for(int i=0;i<n;i++){F u=(i+.5f)/n,an=(hs(i,2)-.5f)*(K==6?4.2f:3.0f),x=-2.6f+u*2.55f;F L=K==3?.55f+.65f*hs(i,3):K==6?.16f+.17f*hs(i,3):.26f+.52f*hs(i,3);L*=1-.22f*fabsf(an);F r=K==3?.10f+.055f*hs(i,5):K==6?.055f+.03f*hs(i,5):.050f+.045f*hs(i,5);V a=arc(x,an,R0(x)-.05f),d=nor(V(.55f+.45f*hs(i,4),cosf(an)+(hs(i,6)-.5f)*.3f,sinf(an)+(hs(i,7)-.5f)*.3f));F hu=K==6?hs(i,8):u;add(a,a+d*L,r,1.5f+.9f*hs(i,9),hu,hs(i,1)*6);if(K!=3&&K!=6&&hs(i,11)>.45f){V d2=nor(d+V(hs(i,12)-.5f,hs(i,13)-.5f,hs(i,14)-.5f)*1.3f);add(a+V(.03f,0,.02f),a+d2*L*.55f,r*.62f,1.5f,hu+.04f,2);}}
 int m=K==6?18:9;for(int i=0;i<m;i++){F g=i*6.2832f/m;V a=OC+V(cosf(g)*.235f,-.13f,sinf(g)*.235f);add(a,a+nor(V(cosf(g)*.75f,1,sinf(g)*.75f))*(.22f+.13f*hs(i,9)),.058f,1.6f,fr(i/(F)m),g);}
 for(int i=0;i<4;i++){F z=-.275f+.183f*i;add(V(.68f,.10f,z),V(1.02f+.05f*(i%2),.25f,z*1.12f),.062f,1.7f,.82f+i*.06f,.5f);}}
Q map(V p){Q h{1e9,0,0};if(MODE){F r=len(p);if(r>1.1f){A(h,r-1.f,GEM);return h;}A(h,gem(p,OR),GEM);crystals(h,p);return h;}
 F f=fist(p),a=arm(p),body=smin(f,a,.12f);A(h,body,SUIT);F ro=len(p-OC);if(ro<.5f)A(h,gem(p-OC,OR),GEM);else A(h,ro-.4f,GEM);
 F w=atan2f(p.z,p.y);F top=mx(0,-p.y-.02f)*.5f;F rock=smax(body-.045f-.02f*vn(p*7.f),-(p.x+2.66f+.09f*sinf(w*5)),.03f)+top;F crk=fabsf(vn(p*V(3.2f,4.5f,4.5f)+V(3))-.5f);rock=smax(rock,-(mx(crk-.018f,-(body-.02f))),.01f);A(h,rock,DARKM,crk);crystals(h,p);return h;}
"""+s[b4:b5]+r"""
static V hsv(F h){h=fr(h)*6;V c(cl(fabsf(h-3)-1),cl(2-fabsf(h-2)),cl(2-fabsf(h-4)));return c*c*.97f+V(.03f);}
static V hue(F t,F fz){switch(K){case 2:{t=cl(t);V a(.22f,.02f,.95f),b(1.f,.03f,.42f),c(1.f,.34f,.02f);return t<.5f?mix(a,b,ss(0,1,t*2)):mix(b,c,ss(0,1,t*2-1));}case 4:return hsv(t*.6f+fz*.9f+.5f);case 5:return mix(V(.75f,.9f,1.f),hsv(t*.9f+.55f+fz*.25f),.45f);case 6:{const V j[6]={V(.10f,.75f,.95f),V(.45f,.06f,1.f),V(1.f,.06f,.55f),V(.05f,1.f,.55f),V(1.f,.45f,.04f),V(.12f,.22f,1.f)};return j[(int)(fr(t)*5.99f)];}default:return hsv(.80f+t*.92f);}}
static V coreC(){return K==2?V(1.f,.55f,.25f):K==5?V(.75f,.9f,1.f):K==4?V(.85f,.8f,1.f):K==6?V(.6f,.85f,1.f):V(1.f,.86f,.7f);}
static V refr(V d,V n,F e){F c=-dot(d,n),k=1-e*e*(1-c*c);return nor(d*e+n*(e*c-sqrtf(mx(k,0))));}
static F GH(V d){F az=atan2f(d.z,d.x)/6.2832f;return K==2?.5f-d.y*.75f:az+.5f+d.y*.15f;}
// inside of the cut gem: the glowing heart, and the far facets seen through the glass
static V gemC(V p,V n,V d,V o){F nv=mx(-dot(d,n),0),fz=powf(1-nv,1.6f);V c(0);for(int k=0;k<3;k++){V r=refr(d,n,1/(1.42f+k*.05f));F tb=1e9;V nb;for(int i=0;i<GN;i++){V f=fibo(i,GN);F dn=dot(r,f);if(dn>1e-4f){F t=(OR-dot(p-o,f))/dn;if(t<tb){tb=t;nb=f;}}}V q=p-o;F b=dot(q,r),m=sqrtf(mx(0,dot(q,q)-b*b));F core=expf(-powf(m/(OR*.50f),2.f)*2.2f);V x=q+r*tb;F fb=.5f+.5f*dot(nb,nor(V(.4f,.8f,.3f)));V hc=hue(GH(nb),fz+.1f*k);V r2=nor(r-nb*(2*dot(r,nb)));V q2=x;F b2=dot(q2,r2),m2=sqrtf(mx(0,dot(q2,q2)-b2*b2));F core2=expf(-powf(m2/(OR*.45f),2.f)*2);V cc=coreC()*(core*3.4f+core2*1.3f)+hc*(.16f+.62f*fb*fb+.95f*core2+.8f*core)+hc*V(1)*sky(r2)*.5f;c=c+V(k==0?cc.x:0,k==1?cc.y:0,k==2?cc.z:0);}F e=1e9,s1=-9,s2=-9;for(int i=0;i<GN;i++){F k=dot(p-o,fibo(i,GN));if(k>s1){s2=s1;s1=k;}else if(k>s2)s2=k;}c=c+mix(hue(GH(nor(p-o)),fz),V(1),.45f)*ss(.012f*(OR/.45f)+.003f,0,s1-s2)*1.1f;V rf=d-n*(2*dot(d,n));c=c+sky(rf)*(.05f+.95f*powf(1-nv,4));return c;}
static V cryC(V p,V n,V d,F h){F nv=mx(-dot(d,n),0),fz=powf(1-nv,1.5f);const C*b=0;F bd=1e9;for(const C&c:CS){V q=p-c.a;F x=dot(q,c.u);F k=len(q-c.u*cl(x,0,c.L))-c.r;if(k<bd){bd=k;b=&c;}}V q=p-b->a;F x=cl(dot(q,b->u)/b->L),y=dot(q,b->v)/b->r,z=dot(q,b->w)/b->r;V hc=hue(h+(x-.5f)*(K==6?.0f:.10f),fz+x*.2f);V r=refr(d,n,1/1.45f);F in=fabsf(dot(r,b->v)),in2=fabsf(dot(r,b->w));F bf=.5f+.5f*sinf(floorf((atan2f(y+r.x*1.3f,z+r.z*1.3f)+3.2f)/1.047f)*2.4f+b->L*40);F vein=powf(1-fabsf(fbm(V(x*3,y*.8f,z*.8f)+V(h*30),4)*2-1),7);V c=hc*(.10f+.85f*powf(1-x,2.2f)+.40f*bf*bf+.28f*in+.5f*x*x*x)+mix(hc,V(1),.6f)*(vein*.35f+expf(-x*7)*.5f);c=c+hc*sky(r)*.75f;F a=atan2f(y,z),eg=fabsf(fr(a/1.0472f+.5f)-.5f);c=c+mix(hc,V(1),.5f)*ss(.06f,.0f,fabsf(fr(a/1.0472f)-.5f)-.0f>.0f?eg*0+fabsf(fr(a/1.0472f+.5f))*0+.5f-fabsf(fr(a/1.0472f)-.5f):0)*.5f;V rf=d-n*(2*dot(d,n));c=c+sky(rf)*(.06f+.94f*powf(1-nv,4));return c;}
"""+s[b6:]
def R(a,b):
    global out
    assert out.count(a)==1,(out.count(a),a[:70]);out=out.replace(a,b)
i=out.index("case SUIT:{");j=out.index("case METAL:{");out=out[:i]+"case SUIT:{al=V(.014f,.016f,.021f);me=.35f;ro=.36f;F hx=ss(0.f,.25f,fabsf(sinf(p.x*40+an*9)*sinf(p.x*40-an*9)));al=al*(.45f+.8f*hx);if(p.x<-2.7f){F ln=ss(.020f,.008f,fabsf(fabsf(an)-1.95f)*R0(p.x));em=V(.1f,1.7f,3.f)*ln;}break;}"+out[j:]
i=out.index("case METAL:{");j=out.index("case DARKM:{");out=out[:i]+out[j:]
i=out.index("case GOLD:");j=out.index("V c=em;V L=");out=out[:i]+"case GEM:{V o2=MODE?V(0):OC;return gemC(p,n,d,o2)*(MODE?1.25f:1.5f);}case CRY:return cryC(p,n,d,h.g)*1.15f;}\n if(h.m==DARKM){F u=cl((p.x+2.6f)/2.55f);em=hue(K==6?hs(floorf(p.x*2),3):u,0)*ss(.030f,.004f,h.g)*1.6f;}\n "+out[j:]
R("V(1.8f,.9f,.3f)*oi*.6f","coreC()*V(1.5f)*oi*.6f");R("V(2.6f,1.5f,.6f)*(1.f/","coreC()*2.2f*(1.f/")
R("K=atoi(v[1]);","K=atoi(v[1]);MODE=c>5;if(MODE){OC=V(0);OR=K==6?.38f:.46f;}else OR=.20f;build();")
R("V ta(-.45f,.06f,0),e=V(2.15f,1.75f,2.75f);e=ta+nor(e)*4.5f;","V ta(-.45f,.06f,0),e=V(2.15f,1.75f,2.75f);e=ta+nor(e)*4.5f;if(MODE){ta=V(0);e=nor(V(.7f,.55f,1.f))*2.2f;}")
out=out.replace("h.m!=ORB","true").replace("ORB:return orbC(n,v)*1.15f;","ORB:break;")
open('cr.cpp','w').write(out)
t=open('pair.py').read() if __import__('os').path.exists('pair.py') else ''
