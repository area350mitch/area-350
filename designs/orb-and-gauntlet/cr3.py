s=open('cr2.cpp').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
# K 1..4 become the mixes; arm uses F3 layout, colors rainbow
R("int K,MODE=0;","int K,G=1,MODE=0;struct Mx{F base,spk;int nsp;F core,web,ring,disc;}MX[5]={{},{.40f,.34f,90,0,1.f,1.f,1.f},{.0f,0,0,1.f,1.2f,1.f,1.1f},{.46f,.50f,60,0,.8f,.8f,1.3f},{.34f,.24f,120,0,1.6f,1.5f,.7f}};")
a=s.index(" if(K==3){F sp=0;");b=s.index(" if(K==4){F b=-2,c=-2;int id=0;");s=s[:a]+""" if(K==3){const Mx&m=MX[G];if(G==2){F sp=0,bk=-1;for(int i=0;i<46;i++){F k=dot(q,fibo(i,46))/(r+1e-5f);bk=mx(bk,k);}F an=acosf(cl(bk,-1,1))*r;F e=mx(an-.085f*cl((1.02f-r)/.50f),mx(.52f-r,r-1.02f));hu=1;return mn(e*.7f,r-.30f);}F sp=0;F co=1-5.2f/m.nsp*1.05f;for(int i=0;i<m.nsp;i++){F k=dot(q,fibo(i,m.nsp))/(r+1e-5f);if(k>co)sp=mx(sp,powf((k-co)/(1-co),2.4f));}F w=.5f+.5f*sinf(q.x*3+q.y*4.3f+1.2f)*sinf(q.z*3.7f);hu=sp;return (r-(m.base+m.spk*sp*(.45f+.55f*w)))*.42f;}
"""+s[b:]
R("if(K==3){em=V(0);}","""if(K==3){const Mx&m=MX[G];
  if(m.web>0){V g=q*8.2f;F gy=fabsf(sinf(g.x)*cosf(g.y)+sinf(g.y)*cosf(g.z)+sinf(g.z)*cosf(g.x));F hi=G==2?.58f:m.base+m.spk*.75f,lo=G==2?.32f:m.base*.9f;F li=ss(.17f,0.f,gy)*ss(hi,hi-.10f,r)*ss(lo-.04f,lo+.04f,r);em=em+hsv(r*1.3f+q.y*.3f+.55f)*li*3.0f*m.web;ab+=li*.9f;}
  for(int i=0;i<6;i++){V a=nor(fibo(i,6)+V(.25f,.1f,.1f));F R=.86f+.055f*i;F h=dot(q,a);V e=q-a*h;F l=len(e);F d2=h*h+(l-R)*(l-R);if(d2>.03f)continue;V u=nor(cross(a,V(.3f,1,.2f))),w=cross(a,u);F an=atan2f(dot(e,u),dot(e,w));F tr=powf(.5f+.5f*cosf(an+i*1.9f),3.f);em=em+hsv(i/6.f+.5f)*expf(-d2*4200)*(.45f+5.f*tr)*2.0f*m.ring;V bp=(w*cosf(-i*1.9f)+u*sinf(-i*1.9f))*R;V b3=q-bp;em=em+mix(hsv(i/6.f+.5f),V(1),.6f)*expf(-dot(b3,b3)*800)*10.f*m.ring;}
  {V n=nor(V(-.35f,1,.28f));F h=dot(q,n);V e=q-n*h;F R=len(e);V u=nor(cross(n,V(1,0,0))),w=cross(n,u);F an=atan2f(dot(e,u),dot(e,w));F sw=an-9.f*powf(R,.6f);F tex=fbm(V(cosf(sw)*2.2f,sinf(sw)*2.2f,R*9),5);F r0=G==2?.36f:m.base+m.spk*.30f;F di=expf(-powf(h/(.012f+.035f*R),2.f))*ss(r0,r0+.07f,R)*ss(1.32f,.70f,R);F hot=ss(1.0f,r0,R);em=em+mix(mix(V(.45f,.05f,1.f),V(1.f,.08f,.45f),ss(0,.5f,hot)),V(1.f,.75f,.35f),ss(.5f,1.f,hot))*di*powf(tex*1.75f,3.2f)*10.f*m.disc;}
  if(G==2)em=em+V(.5f,.35f,1.f)*expf(-powf((r-.33f)*30,2.f))*1.2f;}""")
R("cR=OR*1.25f","cR=OR*1.36f");R("ss(.9" if False else "if(K==2){F m=sqrtf(mx(0,dot(q,q)-b*b))/OR;if(t>-b)","if(K==3&&G==2){F m=sqrtf(mx(0,dot(q,q)-b*b))/OR;sum=sum+(V(1.f,.72f,.42f)*2.4f*expf(-powf((m-.315f)*62,2.f))+V(.6f,.35f,1.f)*.5f*expf(-powf((m-.36f)*16,2.f)));}if(K==2){F m=sqrtf(mx(0,dot(q,q)-b*b))/OR;if(t>-b)")
R("F val=ss(.16f,.0f,h.g);","if(G==2&&len(q)<.34f)return V(.002f);F val=ss(.16f,.0f,h.g);")
R("const int NS=K==5?110:64;","const int NS=MODE?170:90;")
R("int m=K==3?0:K==2?16:14;","int m=18;")
R("V a=OC+V(cosf(g)*q,K==4?-.04f:-.13f,sinf(g)*q);","V a=OC+V(cosf(g)*.30f,-.13f,sinf(g)*.30f);");R("*(.16f+.11f*hs(i,9)),.046f,1.6f","*(.17f+.13f*hs(i,9)),.040f,2.4f")
R("K=atoi(v[1]);MODE=c>5;","G=atoi(v[1]);K=3;MODE=c>5;");R("OR=K==1?.44f:K==5?.46f:K==2?.56f:.54f;}else OR=K==2?.30f:K==3?.27f:.24f;","OR=.50f;}else OR=.27f;")
open('cr3.cpp','w').write(s)
t=open('prc2.py').read().replace("./cr2'","./cr3'").replace("'F'+str(k)","'G'+str(k)");i=t.index('T={');j=t.index('}',i)+1;open('prc3.py','w').write(t[:i]+"T={1:(.75,.45,1),2:(.8,.4,.95),3:(.8,.4,.95),4:(.5,.6,1)}"+t[j:])
