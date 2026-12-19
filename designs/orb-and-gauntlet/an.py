s=open('cr3.cpp').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
R("int K,G=1,MODE=0;","int K,G=2,MODE=0;F TP=1,TM=0,FRONT=-2.66f;")
R("static F solidOrb(V q,F&hu){F r=len(q);","static F solidOrb(V q,F&hu){F r=len(q);q=rx(ry(q,TM*.9f),TM*.35f);")
R("static void vol(V q,V&em,F&ab){","static void vol(V q,V&em,F&ab){q=rz(ry(q,-TM*.7f),.12f*sinf(TM*1.3f));")
# crystals fly out of the orb and land
i=s.rindex("}}\nstatic F solidOrb");R("}}\nstatic F solidOrb","""}
 vector<C> O;O.swap(CS);int ix=0;for(C c:O){ix++;F ux=cl((.95f-c.a.x)/3.6f),t0=.36f+.46f*ux+.02f*hs(ix,44),k=(TP-t0)/.085f;if(k<=0)continue;F e=cl(k);e=e*e*(3-2*e);F gr=(TP-t0-.075f)/.11f;F g=gr<=0?.0f:gr>=1?1.f:1+(-powf(2,-8*gr)*cosf(gr*9.f));F sc=mx(.30f*e,g);V off=c.u*(.34f*sinf(e*3.1416f))+cross(c.u,V(1,0,0))*(.22f*sinf(e*3.1416f)*(hs(ix,45)-.5f)*2);c.a=mix(OC,c.a,e)+off;c.L*=sc;c.r*=mix(.65f,1.f,cl(g));F w=(1-e)*(5+4*hs(ix,46));V u=c.u*cosf(w)+c.v*sinf(w);c.v=c.v*cosf(w)-c.u*sinf(w);c.u=u;if(c.L>.01f)CS.push_back(c);}}
static F solidOrb""")
R("-(p.x+2.66f+.09f*sinf(w*5))","-(p.x-FRONT+.09f*sinf(w*5)+.07f*sinf(w*9+2))")
R("if(p.x<-2.7f){F ln","if(p.x<mx(FRONT,-9.f)-.04f&&p.x<.0f){F ln")
R("A(h,tory(p-V(OC.x,.235f,0),.215f,.035f),DARKM,9);","{F k=ss(.33f,.42f,TP);if(k>0)A(h,tory(p-V(.40f,.235f,0),.215f*k,.035f*k),DARKM,9);}")
# the rock front glows where it is spreading
R("*ss(.030f,.004f,h.g)*1.6f;}","*ss(.030f,.004f,h.g)*1.6f*(1+2.2f*ss(.5f,0.f,fabsf(p.x-FRONT)))+(h.g<5?mix(hsv(u*1.1f+.5f),V(1),.5f)*ss(.10f,.0f,p.x-FRONT)*3.5f*ss(.99f,.94f,TP):V(0));}")
a=s.index("int main(");s=s[:a]+r"""int main(int c,char**v){G=2;K=3;TP=atof(v[1]);TM=atof(v[2]);int W=atoi(v[3]);int ss_=atoi(v[4]);
 F dn=ss(.12f,.36f,TP);F hov=.05f*sinf(TM*2.4f)*(1-dn);OC=mix(V(.46f,1.06f+hov,.05f),V(.40f,.36f,0),dn*dn*(1+.0f));OR=mix(.46f,.27f,ss(.14f,.37f,TP));FRONT=mix(.95f,-2.66f,ss(0,1,(TP-.34f)/.52f));if(TP<.335f)FRONT=3;build();
 vector<float> im(W*W*4);V ta(-.42f,.20f,0),e=ry(V(2.15f,1.75f,2.75f),.16f*sinf(TM*.55f));e=ta+nor(e)*4.75f;V f=nor(ta-e),r=nor(cross(f,V(-.18f,1,0))),u=cross(r,f);atomic<int> row{0};vector<thread> T;for(int k=0;k<2;k++)T.emplace_back([&]{int y;while((y=row++)<W)for(int x=0;x<W;x++){V s(0);F al=0;for(int j=0;j<ss_*ss_;j++){F px=((x+(j%ss_+.5f)/ss_)/W*2-1)*.42f,py=(1-(y+(j/ss_+.5f)/ss_)/W*2)*.42f;V d=nor(f+r*px+u*py);GA=1;V q=shade(e,d,0);if(q.x>=0){s=s+q;al+=GA;}}F n=ss_*ss_;float*o=&im[(y*W+x)*4];o[0]=s.x/n;o[1]=s.y/n;o[2]=s.z/n;o[3]=al/n;}});for(auto&t:T)t.join();V oo=OC-e;printf("%f %f %f\n",(dot(oo,r)/dot(oo,f)/.42f+1)/2,(1-dot(oo,u)/dot(oo,f)/.42f)/2,OR);FILE*g=fopen(v[5],"wb");fwrite(im.data(),4,im.size(),g);fclose(g);}
"""
open('an.cpp','w').write(s)
