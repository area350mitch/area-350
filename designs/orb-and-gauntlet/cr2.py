s=open('cr.cpp').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
a=s.index("static void build(){");b=s.index("Q map(V p){")
s=s[:a]+r"""
static V shP[64],shN[64];static F shO[64];const int SN=44;
static void build(){CS.clear();for(int i=0;i<SN;i++){shN[i]=fibo(i,SN);shO[i]=hs(i,21);}
 if(MODE){if(K==1)for(int i=0;i<46;i++){F g=i*2.39996f,R=.60f+.10f*hs(i,3),y=(hs(i,5)-.5f)*.16f;V c=rz(rx(V(cosf(g)*R,y,sinf(g)*R),.42f),.30f),d=nor(V(hs(i,6)-.5f,hs(i,7)-.5f,hs(i,8)-.5f));F L=.05f+.08f*hs(i,9);add(c-d*L*.5f,c+d*L*.5f,.016f+.014f*hs(i,4),1.6f,hs(i,8),i);}
  if(K==5)for(int i=0;i<60;i++){V c=fibo(i,60);F L=.05f+.07f*hs(i,9);add(c*.47f,c*(.47f+L),.026f,1.4f,hs(i,8),i);}return;}
 int n=K==3?150:K==4?80:K==6?132:K==2?120:130;for(int i=0;i<n;i++){F u=(i+.5f)/n,an=(hs(i,2)-.5f)*4.2f,x=-2.6f+u*2.55f;F L=.14f+.19f*hs(i,3),r=.048f+.03f*hs(i,5),hu=hs(i,8),lift=-.05f,fw=.55f+.45f*hs(i,4);V tw((hs(i,6)-.5f)*.3f,(hs(i,7)-.5f)*.3f,0);
   if(K==2){L=.20f+.34f*hs(i,3)*(1-.2f*fabsf(an));r=.034f+.022f*hs(i,5);fw=2.3f;hu=u*.9f+.1f*hs(i,8);tw=V(0);}
   if(K==3){L=.16f+.40f*powf(hs(i,3),2.f)+.12f*(1-u);r=.028f+.016f*hs(i,5);fw=.15f;hu=u;}
   if(K==4){L=.16f+.24f*hs(i,3);r=.050f+.035f*hs(i,5);lift=.07f+.17f*hs(i,10);}
   if(K==6){int k=i%12,j=i/12;x=-2.52f+j*.235f;an=(k-5.5f)*.36f+(j%2)*.18f;L=.17f+.07f*(j%3==0);r=.052f;fw=.45f;hu=j/11.f+k*.012f;tw=V(0);}
   V a=arc(x,an,R0(x)+lift),d=nor(V(fw,cosf(an)+tw.x,sinf(an)+tw.y));if(K==4)a=a-d*.05f;add(a,a+d*L,r,(K==3?4.5f:K==2?3.f:1.3f)+.6f*hs(i,9),hu,hs(i,1)*6);}
 int m=K==3?0:K==2?16:14;for(int i=0;i<m;i++){F g=i*6.2832f/m;F q=K==4?.31f:.27f;V a=OC+V(cosf(g)*q,K==4?-.04f:-.13f,sinf(g)*q);add(a,a+nor(V(cosf(g)*.9f,1,sinf(g)*.9f))*(.16f+.11f*hs(i,9)),.046f,1.6f,fr(i/(F)m),g);}
 for(int i=0;i<4;i++)for(int j=0;j<3;j++){F z=-.275f+.183f*i+(j-1)*.05f;V a(.62f+j*.12f,.14f-.02f*j,z);add(a,a+nor(V(1.1f,.9f,z*.6f))*(.14f+.08f*hs(i,j)),.034f,1.6f,hs(i,j,3),j);}}
static F solidOrb(V q,F&hu){F r=len(q);if(r>1.35f)return r-1.2f; // unit size
 if(K==3){F sp=0;for(int i=0;i<90;i++){F k=dot(q,fibo(i,90))/(r+1e-5f);if(k>.965f)sp=mx(sp,powf((k-.965f)/.035f,2.6f));}F w=.5f+.5f*sinf(q.x*3+q.y*4.3f+1.2f)*sinf(q.z*3.7f);hu=sp;return (r-(.60f+.40f*sp*(.30f+.70f*w)))*.42f;}
 if(K==4){F b=-2,c=-2;int id=0;for(int i=0;i<SN;i++){F k=dot(q,shN[i]);if(k>b){c=b;b=k;id=i;}else if(k>c)c=k;}F off=.10f*shO[id];V d=shN[id];F h=dot(q,d)-(.78f+off);F g=(b-c)*.5f;F e=mx(fabsf(h)-.085f,(.075f+.35f*mx(0,-h)*.4f-g)*.9f);hu=hs(id,8);return e*.75f;}
 return 1e9;}
"""+s[b:]
a=s.index("Q map(V p){");b=s.index("static V N(V p)")
s=s[:a]+r"""Q map(V p){Q h{1e9,0,0};F hu=0;if(MODE){F d=solidOrb(p*(1/OR),hu)*OR;if(d<1e5f)A(h,d,K==3?METAL:GEM,hu);crystals(h,p);F b=len(p)-OR*1.5f;if(h.d>1e5f)A(h,mx(b,.3f),SUIT);return h;}
 F f=fist(p),a=arm(p),body=smin(f,a,.12f);A(h,body,SUIT);V q=p-OC;F ro=len(q);if(ro<OR*1.7f){F d=solidOrb(q*(1/OR),hu)*OR;A(h,d,K==3?METAL:GEM,hu);}else A(h,ro-OR*1.5f,GEM);A(h,tory(p-V(OC.x,.235f,0),.215f,.035f),DARKM,9);
 F w=atan2f(p.z,p.y);F top=mx(0,-p.y-.02f)*.5f;F rock=smax(body-.045f-.012f*vn(p*7.f),-(p.x+2.66f+.09f*sinf(w*5)),.03f)+top;F crk=K==6?.5f*fabsf(fr((p.x+2.40f)/.235f)-.5f)+.0f:fabsf(vn(p*V(3.2f,4.5f,4.5f)+V(3))-.5f);if(K==6&&p.x>.0f)crk=1;rock=smax(rock,-(mx(crk-.018f,-(body-.02f))),.01f);A(h,rock,DARKM,crk);crystals(h,p);return h;}
"""+s[b:]
# gem now = floating shard glass, metal = living metal
R("case GEM:{V o2=MODE?V(0):OC;return gemC(p,n,d,o2)*(MODE?1.25f:1.5f);}","case GEM:{V q=(p-OC)*(1/OR);F nv=mx(dot(n,v),0);V hc=hue(h.g,powf(1-nv,1.5f));V rr=refr(d,n,1/1.4f);F in=expf(-powf(len(cross(q,rr)),2.f)*5);F dp=ss(1.0f,.68f,len(q));return hc*(.16f+.55f*dp)+mix(hc,coreC(),.6f)*(in*1.5f+dp*dp*.8f)+hc*sky(rr)*.5f+sky(d-n*(2*dot(d,n)))*(.06f+.94f*powf(1-nv,4));}case METAL:{V q=(p-OC)*(1/OR);F nv=mx(dot(n,v),0);V rr=d-n*(2*dot(d,n));V f1=hsv(nv*1.1f+q.y*.25f+.62f);V c=sky(rr)*mix(V(.9f),f1*1.6f,.75f)*1.15f+f1*.10f+f1*powf(1-nv,3)*.6f;F val=ss(.16f,.0f,h.g);c=c+mix(hsv(q.x*.4f+q.y*.3f+.75f),V(1),.25f)*val*(.12f+.75f*powf(fbm(q*3.f+V(4),4)*1.6f,3));return c;}")
# the energy inside: marched through
a=s.index("V shade(V o,V d,int dep){");R("V shade(V o,V d,int dep){","V surf(V o,V d,int dep,F&tt){tt=1e9;");R("V p=o+d*t,n=N(p),v=d*-1;","tt=t;V p=o+d*t,n=N(p),v=d*-1;")
s=s.replace("if(dep)return bg;F r=sqrtf(d.y*d.y+d.z*d.z);return V(-1);}","if(dep)return bg;return V(-1);}").replace("V rc=ro<.4f&&dep<1?shade(p+n*.004f,r,dep+1):sky(r);","F t9;V rc=ro<.4f&&dep<1?surf(p+n*.004f,r,dep+1,t9):sky(r);")
R("int main(",r"""static void vol(V q,V&em,F&ab){F r=len(q);em=V(0);ab=0;V cc=coreC();
 if(K==1){V w=q*2.1f;F a=r*3.2f;w=ry(w,a);w=w+V(fbm(w+V(1),3),fbm(w+V(5),3),fbm(w+V(9),3))*1.5f;F n=fbm(w,4);F f=powf(cl(1-fabsf(n*2.1f-1.f)),13);F ed=ss(1.0f,.72f,r);em=hsv(fbm(q*1.7f+V(12),3)*2.2f+.1f)*f*ed*7.f+cc*expf(-r*r*26)*9.f+hsv(q.y*.5f+q.x*.4f+.7f)*expf(-powf((r-.93f)*26,2.f))*.45f;ab=.5f*f*ed;}
 if(K==2){V n=nor(V(-.35f,1,.28f));F h=dot(q,n);V e=q-n*h;F R=len(e);V u=nor(cross(n,V(1,0,0))),w=cross(n,u);F an=atan2f(dot(e,u),dot(e,w));F sw=an*1.f-9.f*powf(R,.6f);F tex=fbm(V(cosf(sw)*2.2f,sinf(sw)*2.2f,R*9),5);F di=expf(-powf(h/(.014f+.045f*R),2.f))*ss(.40f,.48f,R)*ss(1.12f,.62f,R);F hot=ss(.95f,.42f,R);em=mix(mix(V(.45f,.05f,1.f),V(1.f,.08f,.45f),ss(0,.5f,hot)),V(1.f,.75f,.35f),ss(.5f,1.f,hot))*di*powf(tex*1.75f,3.2f)*13.f;if(r<.36f)ab=60;em=em+V(.35f,.25f,1.f)*expf(-powf((r-.39f)*30,2.f))*.8f;}
 if(K==3){em=V(0);}
 if(K==4){F n=fbm(q*4.f+V(3),4);em=cc*expf(-r*r*17)*6.5f+hsv(fbm(q*2.f,3)*2+.5f)*powf(cl(1-fabsf(n*2-1)),9)*ss(.85f,.3f,r)*4.f;}
 if(K==5){V g=q*9.5f;F gy=fabsf(sinf(g.x)*cosf(g.y)+sinf(g.y)*cosf(g.z)+sinf(g.z)*cosf(g.x));F li=ss(.16f,.0f,gy)*ss(.98f,.90f,r)*ss(.22f,.36f,r);em=hsv(r*1.1f+q.y*.22f+.35f)*li*2.6f*(.3f+1.6f*expf(-r*r*3));em=em+cc*expf(-r*r*34)*9.f;ab=li*1.6f;}
 if(K==6){for(int i=0;i<9;i++){V a=fibo(i,9);a=nor(a+V(.2f,.1f,0));F R=.50f+.055f*i;F h=dot(q,a);V e=q-a*h;F l=len(e);F d2=h*h+(l-R)*(l-R);V u=nor(cross(a,V(.3f,1,.2f))),w=cross(a,u);F an=atan2f(dot(e,u),dot(e,w));F tr=powf(.5f+.5f*cosf(an+i*1.9f),3.f);em=em+hsv(i/9.f+.5f)*expf(-d2*5200)*(.35f+5.f*tr)*2.2f;V bp=(w*cosf(-i*1.9f)+u*sinf(-i*1.9f))*R;V b3=q-bp;em=em+mix(hsv(i/9.f+.5f),V(1),.6f)*expf(-dot(b3,b3)*900)*9.f;}F n=fbm(q*5.f,4);em=em+cc*expf(-r*r*30)*9.f+hsv(n*2)*powf(cl(1-fabsf(n*2-1)),8)*ss(.5f,.1f,r)*3.f;}}
V shade(V o,V d,int dep){F t;V c=surf(o,d,dep,t);V q=o-OC;F b=dot(q,d),cR=OR*1.2f,dd=b*b-dot(q,q)+cR*cR;bool miss=c.x<0;if(dd<0)return c;F s=sqrtf(dd),t0=-b-s,t1=mn(-b+s,t);if(t1<=t0)return c;const int NS=K==5?110:64;F st=(t1-t0)/NS;V sum(0);F tr=1;F j=hs(d.x*913,d.y*717);for(int i=0;i<NS;i++){V e;F ab;vol((o+d*(t0+st*(i+j))-OC)*(1/OR),e,ab);F k=st/OR;sum=sum+e*(tr*k);tr*=expf(-ab*k*2.2f);if(tr<.01f)break;}
 if(K==2){F m=sqrtf(mx(0,dot(q,q)-b*b))/OR;if(t>-b)sum=sum+(V(1.f,.72f,.42f)*2.6f*expf(-powf((m-.395f)*62,2.f))+V(.6f,.35f,1.f)*.5f*expf(-powf((m-.44f)*16,2.f)));}
 if(miss){if(MODE||1){F lum=mx(sum.x,mx(sum.y,sum.z));GA=mx(1-tr,cl(lum*.9f));return sum;}}GA=1;return c*tr+sum;}
int main(""")
R("V orbC" if False else "static V hsv(F h)","thread_local F GA=1;\nstatic V hsv(F h)")
R("V q=shade(e,d,0);if(q.x>=0){s=s+V(q.x/(1+q.x*.0f),q.y,q.z);al+=1;}","GA=1;V q=shade(e,d,0);if(q.x>=0){s=s+q;al+=GA;}")
# colors
a=s.index("static V hue(F t,F fz){");b=s.index("static V coreC(){");s=s[:a]+"""static V hue(F t,F fz){const V j[6]={V(.06f,.75f,1.f),V(.45f,.05f,1.f),V(1.f,.05f,.55f),V(.04f,1.f,.55f),V(1.f,.42f,.04f),V(.10f,.20f,1.f)};if(K==2){t=fr(t);return t<.5f?mix(V(.30f,.03f,1.f),V(1.f,.04f,.5f),ss(0,1,t*2)):mix(V(1.f,.04f,.5f),V(1.f,.45f,.06f),ss(0,1,t*2-1));}if(K==3)return hsv(t*.7f+fz*.8f+.55f);if(K==6)return hsv(t*.92f+.5f);return j[(int)(fr(t)*5.99f)];}
"""+s[b:]
a=s.index("static V coreC(){");b=s.index("static V refr(");s=s[:a]+"static V coreC(){return K==2?V(1.f,.55f,.45f):K==3?V(.7f,.6f,1.f):K==6?V(.75f,.95f,1.f):V(.80f,.90f,1.f);}\n"+s[b:]
R("OR=K==6?.38f:.46f;}else OR=.20f;","OR=K==1?.44f:K==5?.46f:K==2?.56f:.54f;}else OR=K==2?.30f:K==3?.27f:.24f;")
R("F u=cl((p.x+2.6f)/2.55f);em=hue(K==6?hs(floorf(p.x*2),3):u,0)*ss(.030f,.004f,h.g)*1.6f;","F u=cl((p.x+2.6f)/2.55f);em=(K==6?hsv(u*.92f+.5f):K==2||K==3?hue(u*.95f,0):hsv(u*1.1f+.5f))*ss(.030f,.004f,h.g)*1.6f;")
open('cr2.cpp','w').write(s)
t=open('prc.py').read().replace("./cr'","./cr2'").replace("'8'+'ABCDEF'[k-1]","'F'+str(k)").replace("T={1:(1,.8,.7),2:(1,.35,.4),3:(1,.8,.7),4:(.7,.7,1),5:(.6,.8,1),6:(.45,.6,1)}","T={1:(.6,.55,1),2:(.8,.3,.8),3:(.5,.5,1),4:(.55,.75,1),5:(.4,.8,1),6:(.5,.75,1)}")
open('prc2.py','w').write(t)
