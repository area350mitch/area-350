#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <thread>
#include <atomic>
#include <algorithm>
using namespace std; typedef float F;
struct V{F x,y,z;V(F a=0):x(a),y(a),z(a){}V(F a,F b,F c):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}static inline V operator*(V a,F b){return V(a.x*b,a.y*b,a.z*b);}
static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline F len(V a){return sqrtf(dot(a,a));}static inline V nor(V a){return a*(1/(len(a)+1e-9f));}
static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline F cl(F a,F l=0,F h=1){return a<l?l:a>h?h:a;}static inline F mx(F a,F b){return a>b?a:b;}static inline F mn(F a,F b){return a<b?a:b;}
static inline F mix(F a,F b,F k){return a+(b-a)*k;}static inline V mix(V a,V b,F k){return a+(b-a)*k;}static inline F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline F smin(F a,F b,F k){F h=mx(k-fabsf(a-b),0)/k;return mn(a,b)-h*h*k*.25f;}static inline F smax(F a,F b,F k){return -smin(-a,-b,k);}
static inline F fr(F x){return x-floorf(x);}
static inline F hs(F a,F b,F c=0){return fr(sinf(a*127.1f+b*311.7f+c*74.7f)*43758.547f);}
F vn(V p){F i=floorf(p.x),j=floorf(p.y),k=floorf(p.z);V f(p.x-i,p.y-j,p.z-k);f=f*f*(V(3)-f*2);F r=0;for(int c=0;c<8;c++){int a=c&1,b=c>>1&1,d=c>>2;r+=hs(i+a,j+b,k+d)*(a?f.x:1-f.x)*(b?f.y:1-f.y)*(d?f.z:1-f.z);}return r;}
F fbm(V p,int n){F a=.5,s=0;while(n--){s+=a*vn(p);p=p*2.03f+V(3.1f);a*=.5f;}return s;}
static inline F box(V p,V b,F r){V q(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);return len(V(mx(q.x,0),mx(q.y,0),mx(q.z,0)))+mn(mx(q.x,mx(q.y,q.z)),0)-r;}
static inline F ell(V p,V r){F a=len(V(p.x/r.x,p.y/r.y,p.z/r.z)),b=len(V(p.x/r.x/r.x,p.y/r.y/r.y,p.z/r.z/r.z));return a*(a-1)/(b+1e-6f);}
static inline F cap(V p,V a,V b,F r0,F r1){V q=p-a,d=b-a;F h=cl(dot(q,d)/dot(d,d));return len(q-d*h)-mix(r0,r1,h);}
static inline F cylx(V p,F h,F r,F e){F a=sqrtf(p.y*p.y+p.z*p.z)-r+e,b=fabsf(p.x)-h+e;return mn(mx(a,b),0)+sqrtf(mx(a,0)*mx(a,0)+mx(b,0)*mx(b,0))-e;}
static inline F cyly(V p,F h,F r,F e){return cylx(V(p.y,p.x,p.z),h,r,e);}
static inline F torx(V p,F R,F r){F a=sqrtf(p.y*p.y+p.z*p.z)-R;return sqrtf(a*a+p.x*p.x)-r;}
static inline F tory(V p,F R,F r){F a=sqrtf(p.x*p.x+p.z*p.z)-R;return sqrtf(a*a+p.y*p.y)-r;}
static inline V rx(V p,F a){F c=cosf(a),s=sinf(a);return V(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}static inline V ry(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}static inline V rz(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}

static int S;
struct H{F d;int m;};
static inline void U(H&h,F d,int m){if(d<h.d){h.d=d;h.m=m;}}
enum{SK,GL,TE,DK,BN};
static inline F tooth(V p,V a,V dir,F L,F r){return cap(p,a,a+dir*L,r,0.002f);}
H map(V p){H h={1e9,SK};V q=p;q.x=fabsf(p.x);F rv=fabsf(vn(p*9.f)-.5f);F sk=.008f*fbm(p*22.f,3)+.02f*fbm(p*5.f,2)-.012f*ss(.06f,.0f,rv)+.006f*sinf(p.y*90.f+fbm(p*4.f,2)*9.f)*fbm(p*3.f,2);
 // a dark robe with a tall queen's collar
 F A=atan2f(p.x,p.z+.2f);F tor=ell(p-V(0,.7f,-.12f),V(.78f,.5f,.4f));tor=smin(tor,ell(p-V(0,.1f,-.1f),V(.65f,.8f,.42f)),.3f);tor+=.018f*sinf(A*13.f+p.y*2.f)*ss(.9f,.2f,p.y);
 F col=mx(ell(p-V(0,1.45f,-.32f),V(.72f,.85f,.2f)),-ell(p-V(0,1.45f,-.22f),V(.66f,.8f,.2f)));col=mx(col,-(p.z+.15f));col=mx(col,p.y-2.25f+.4f*fabsf(p.x)*fabsf(p.x));col=mx(col,1.0f-p.y);
 F robe=smin(tor,col,.08f);for(int k=0;k<(S==6?0:5);k++){F a=-1.f+k*.5f;robe=smin(robe,cap(p,V(sinf(a)*.6f,1.6f+.25f*cosf(a*1.6f),-.32f),V(sinf(a)*.95f,2.35f+.3f*cosf(a*1.6f),-.45f),.03f,.002f),.03f);}
 U(h,robe+.004f*fbm(p*30.f,2),DK);F nk=cap(p,V(0,1.0f,-.08f),V(0,1.55f,-.02f),S==6?.1f:.085f,S==6?.085f:.07f);for(int s=-1;s<2;s+=2)nk=smin(nk,cap(p,V(s*.05f,1.12f,.02f),V(s*.04f,1.52f,.02f),.035f,.03f),.04f);U(h,nk+sk,S==6?BN:SK);F tor2=1e9;tor=tor2;
 if(S==1){ // the hollow crown
  V k=rx(p-V(0,1.72f,0),-.25f);F hd=ell(k,V(.25f,.44f,.31f));hd=smin(hd,ell(k-V(0,-.25f,.12f),V(.17f,.16f,.2f)),.08f);
  for(int i=0;i<4;i++){F a=-.9f+i*.6f;hd=smin(hd,cap(k,V(sinf(a)*.18f,.25f,-.05f),V(sinf(a)*.55f,.9f+.15f*(i==1||i==2),-.45f),.06f,.005f),.05f);}
  for(int i=0;i<5;i++){F a=-1.1f+i*.55f;hd=smin(hd,cap(k,V(sinf(a)*.22f,.12f,-.15f),V(sinf(a)*.7f,.55f,-.7f),.045f,.004f),.04f);}
  for(int s=-1;s<2;s+=2){hd=smin(hd,ell(k-V(s*.17f,-.08f,.17f),V(.07f,.05f,.06f)),.06f);hd=smin(hd,cap(k,V(s*.16f,.1f,.24f),V(0,.13f,.29f),.035f,.03f),.04f);}F eye=ell(V(fabsf(k.x)-.1f,k.y-.03f,k.z-.27f),V(.075f,.06f,.1f));hd=smax(hd,-eye,.02f);hd-=.006f*sinf(k.y*70.f+fbm(k*6.f,2)*6.f)*ss(.0f,.25f,k.z);
  F mo=box(k-V(0,-.27f,.27f),V(.04f+.05f*cl(-(k.y+.27f)*4.f+.5f),.15f,.2f),.01f);hd=smax(hd,-mo,.015f);
  U(h,hd+sk,SK);U(h,len(V(fabsf(k.x)-.1f,k.y-.03f,k.z-.215f))-.012f,GL);U(h,box(k-V(0,-.27f,.15f),V(.02f,.12f,.02f),.01f),GL);
  for(int i=0;i<9;i++){F y=-.4f+i*.032f,w=.04f+.05f*cl(-(y+.27f)*4.f+.5f);for(int s=-1;s<2;s+=2)U(h,tooth(k,V(s*(w+.005f),y,.25f),V(-s,(hs(i,s)-.5f)*.6f,.2f),.05f,.008f),TE);}
  
 }
 if(S==2){ // many eyes
  V c=p-V(0,1.75f,0);F hd=ell(c,V(.36f,.34f,.34f))+.045f*fbm(p*4.f,2);for(int i=0;i<23;i++){F u=hs(i,1)*2.3f-1.15f,v=hs(i,2)*1.2f-.25f;V n=nor(V(sinf(u)*cosf(v),sinf(v),cosf(u)*cosf(v)));hd=smax(hd,-(len(c-V(n.x*.36f,n.y*.34f,n.z*.34f))-(.02f+.025f*hs(i,3))),.015f);}
  for(int i=0;i<2;i++){F s=i?1:-1;V a=V(s*.16f,1.48f,.25f);hd=smin(hd,cap(p,a,a+V(s*.06f,-.22f,.18f),.05f,.02f),.04f);U(h,cap(p,a+V(s*.06f,-.22f,.18f),a+V(-s*.06f,-.34f,.1f),.02f,.003f),BN);}
  U(h,hd+sk,SK);
  for(int i=0;i<23;i++){F u=hs(i,1)*2.3f-1.15f,v=hs(i,2)*1.2f-.25f;V n=nor(V(sinf(u)*cosf(v),sinf(v),cosf(u)*cosf(v)));V e=c-V(n.x*.37f,n.y*.33f,n.z*.35f);F r=.014f+.022f*hs(i,3);U(h,len(e)-r*.9f,GL);}
 }
 if(S==3){ // bone widow
  V k=p-V(0,1.72f,0);F hd=ell(k,V(.2f,.36f,.22f));hd=smin(hd,ell(k-V(0,-.25f,.1f),V(.08f,.2f,.1f)),.05f);
  for(int s=-1;s<2;s+=2){hd=smin(hd,cap(k,V(s*.1f,.25f,-.05f),V(s*.38f,.65f,-.35f),.05f,.003f),.03f);}
  U(h,hd+sk,BN);U(h,ell(V(fabsf(k.x)-.13f,k.y-.08f,k.z-.12f),V(.07f,.1f,.07f))+.006f*fabsf(sinf(k.x*120.f)*sinf(k.y*120.f)),GL);for(int i=0;i<10;i++){F y=-.4f+i*.02f;for(int s=-1;s<2;s+=2)U(h,tooth(k,V(s*.04f,y,.15f),V(-s,-.3f,.3f),.04f,.006f),TE);}
  
  for(int s=-1;s<2;s+=2){V a=V(s*.55f,1.05f,0),b=V(s*1.0f,1.55f,.25f),c=V(s*.85f,2.3f,.55f),d=V(s*.35f,2.0f,.85f);U(h,cap(p,a,b,.07f,.05f)+sk,SK);U(h,cap(p,b,c,.05f,.03f)+sk,SK);U(h,cap(p,c,d,.04f,.002f),TE);}
 }
 if(S==4){ // the drowned
  V k=p-V(0,1.68f,0);F hd=ell(k,V(.3f,.36f,.3f));U(h,hd+sk,SK);F hood=mx(ell(k-V(0,.04f,-.03f),V(.42f,.5f,.42f)),-ell(k-V(0,.0f,.08f),V(.36f,.44f,.4f)));hood=mx(hood,-(k.z-.2f+.3f*k.y));U(h,hood+.01f*fbm(p*9.f,3),DK);
  for(int i=0;i<9;i++){F a=-1.f+i*.25f;V b=V(sinf(a)*.18f,-.15f,.2f+.05f*cosf(a*2));vector<V> c;V cur=b;F r=.045f;for(int j=0;j<7;j++){V nx=cur+V(sinf(a+j*.7f)*.06f,-.12f,.03f+.02f*sinf(j*1.3f+i));U(h,cap(k,cur,nx,r,r*.8f)+sk*.5f,SK);cur=nx;r*=.8f;}}
  U(h,box(rz(k-V(0,.1f,.27f),.0f),V(.12f,.012f,.02f),.005f),GL);
 }
 if(S==5){ // fused to the ship
  V k=p-V(0,1.7f,0);F hd=ell(k,V(.27f,.37f,.3f));U(h,hd+sk,SK);
  for(int i=0;i<7;i++){F a=-1.2f+i*.4f;V st=V(sinf(a)*.2f,.15f+.05f*cosf(a*3),-.15f);V e=st+V(sinf(a)*1.2f,.9f+.3f*hs(i,4),-1.3f);U(h,cap(k,st,e,.045f,.06f)+.006f*sinf(len(k-st)*60.f),DK);}
  V m=k-V(0,-.15f,.26f);F ring=torx(V(m.z,m.y,m.x),.1f,.02f);U(h,ring,BN);for(int i=0;i<14;i++){F a=i*.4488f;V t=V(cosf(a)*.1f,sinf(a)*.1f,0);U(h,tooth(V(m.x,m.y,m.z),t,V(-cosf(a),-sinf(a),-.4f),.06f,.012f),TE);}U(h,len(m-V(0,0,-.08f))-.07f,GL);
  for(int s=-1;s<2;s+=2)U(h,ell(V(k.x-s*.12f,k.y-.08f,k.z-.24f),V(.05f,.022f,.03f)),GL);
 }
 if(S==6){ // the smile
  V k=rx(p-V(0,1.74f,0),.1f);F hd=ell(k-V(0,.09f,-.05f),V(.215f,.3f,.27f));hd=smin(hd,ell(k-V(0,-.15f,.05f),V(.165f,.19f,.18f)),.1f);hd=smin(hd,ell(k-V(0,-.31f,.1f),V(.05f,.05f,.06f)),.08f);
  for(int s=-1;s<2;s+=2){hd=smin(hd,ell(k-V(s*.135f,.0f,.16f),V(.045f,.028f,.05f)),.05f);hd=smax(hd,-ell(k-V(s*.15f,-.11f,.2f),V(.05f,.06f,.04f)),.06f);hd=smax(hd,-ell(k-V(s*.085f,.075f,.235f),V(.055f,.028f,.04f)),.035f);hd=smax(hd,-ell(k-V(s*.016f,-.015f,.262f),V(.007f,.022f,.02f)),.006f);}
  hd=smin(hd,ell(k-V(0,.115f,.19f),V(.16f,.028f,.06f)),.05f);
  F cy=-.135f+2.1f*k.x*k.x;F op=.028f+.03f*ss(.16f,.0f,fabsf(k.x));F mo=mx(fabsf(k.y-cy)-op,fabsf(k.x)-.19f);mo=mx(mo,.04f-k.z);
  hd=smax(hd,-mo,.007f);hd+=.002f*fbm(k*45.f,2)+.0035f*sinf(atan2f(k.y-cy,fabsf(k.x)-.19f)*30.f)*ss(.08f,.02f,len(V(fabsf(k.x)-.19f,k.y-cy,0)));
  U(h,hd,(fabsf(k.y-cy)<op+.002f&&fabsf(k.x)<.185f&&k.z>.02f)?DK:BN);U(h,len(k-V(0,-.12f,.03f))-.025f,GL);
  for(int r=0;r<2;r++)for(int i=0;i<26;i++){F x=-.18f+i*.0144f,y=-.135f+2.1f*x*x;F zz=sqrtf(mx(.02f,1.f-(x*x)/(.205f*.205f)))*.225f+.005f-r*.03f;F L=.03f+.032f*hs(i,r+3)-r*.008f;for(int s=-1;s<2;s+=2)U(h,tooth(k,V(x,y+s*(op-.001f),zz),V((hs(i,s+5)-.5f)*.3f,-s,-.15f),L,.0045f),TE);}
 }
 return h;}
V nrm(V p){F e=.0015f;return nor(V(map(p+V(e,0,0)).d-map(p-V(e,0,0)).d,map(p+V(0,e,0)).d-map(p-V(0,e,0)).d,map(p+V(0,0,e)).d-map(p-V(0,0,e)).d));}
F sh(V p,V l){F r=1,t=.02f;for(int i=0;i<40&&t<3;i++){F d=map(p+l*t).d;r=mn(r,8*d/t);if(r<.01f)break;t+=cl(d,.01f,.2f);}return cl(r);}
F ao(V p,V n){F o=0,w=1;for(int i=1;i<6;i++){F d=i*.04f;o+=w*(d-map(p+n*d).d);w*=.6f;}return cl(1-o*3);}
int main(int ac,char**av){S=atoi(av[1]);int W=atoi(av[2]),Hh=atoi(av[3]);vector<F> img(W*Hh*3);F cyaw=ac>4?atof(av[4]):.15f,cd=ac>5?atof(av[5]):1.55f,ch=ac>6?atof(av[6]):1.35f;V ey(sinf(cyaw)*cd,ch,cosf(cyaw)*cd),ta(0,1.66f,0);V fw=nor(ta-ey),rt=nor(cross(fw,V(0,1,0))),up=cross(rt,fw);
 V G(.25f,1.f,.55f);if(S==3)G=V(1.f,.25f,.15f);if(S==5)G=V(1.f,.55f,.1f);if(S==2)G=V(.9f,1.f,.2f);if(S==6)G=V(.25f,.75f,.7f);
 atomic<int> row(0);auto w=[&]{int y;while((y=row++)<Hh)for(int x=0;x<W;x++){F u=(x+.5f-W*.5f)/Hh*1.25f,v=-(y+.5f-Hh*.5f)/Hh*1.25f;V rd=nor(fw*1.6f+rt*u+up*v);F t=0;H h;bool hit=false;for(int i=0;i<220&&t<8;i++){h=map(ey+rd*t);if(h.d<.0006f*t){hit=true;break;}t+=h.d*.8f;}
  F rr=len(V(u+.05f,v-.18f,0));V c=V(.002f,.003f,.004f)+G*(.10f*expf(-rr*rr*5.f)+.01f);if(hit){V p=ey+rd*t,n=nrm(p);F a=ao(p,n);V vd=rd*-1.f;F nv=mx(dot(n,vd),0);V L1=nor(V(-.5f,.8f,.6f)),L2=nor(V(.6f,.4f,-.9f)),L3=nor(V(0,-1,.4f));
   V al;F sp=.4f,gl=0;if(h.m==SK){F f=fbm(p*7.f,3);al=mix(V(.05f,.035f,.04f),V(.11f,.08f,.09f),f);al=mix(al,G*.08f+V(.02f),ss(.55f,.75f,fbm(p*3.f+V(5),2))*.6f);sp=.6f+.8f*fbm(p*20.f,2);}else if(h.m==GL){gl=1;al=V(0);}else if(h.m==TE){al=V(.5f,.48f,.4f);sp=.9f;}else if(h.m==BN){al=S==6?mix(mix(V(.30f,.31f,.29f),V(.46f,.45f,.42f),fbm(p*9.f,3)),V(.22f,.17f,.24f),ss(.025f,.0f,fabsf(vn(p*14.f)-.5f))*.45f):mix(V(.16f,.15f,.14f),V(.3f,.29f,.26f),fbm(p*9.f,3));sp=.5f;}else{al=S==6?V(.06f,.008f,.012f):V(.012f,.011f,.016f);sp=S==6?1.2f:.15f;}
   F d1=mx(dot(n,L1),0)*sh(p+n*.003f,L1),d2=mx(dot(n,L2),0),d3=mx(dot(n,L3),0);V hv=nor(L1+vd);F s1=powf(mx(dot(n,hv),0),60)*sp;V hv2=nor(L2+vd);F s2=powf(mx(dot(n,hv2),0),40)*sp;
   F wr=cl((dot(n,L3)+.3f)/1.3f);c=al*((S==6?V(.7f,.68f,.72f):V(.45f,.5f,.65f))*d1*(S==6?1.0f:.4f)+G*d2*1.9f+G*wr*.9f+V(.015f))*a+V(.6f,.65f,.8f)*s1*.5f+G*s2*1.4f+G*powf(1-nv,4)*.25f*a;if(gl>0)c=G*1.7f+V(1)*.35f*powf(nv,4);}
  // glow halo from emissive parts
  F gg=0;{F tt=0;for(int i=0;i<60&&tt<(hit?t:6);i++){V p=ey+rd*tt;H q=map(p);if(q.m==GL)gg+=.0025f/(.002f+q.d*q.d*40);tt+=mx(q.d*.9f,.02f);}}c=c+G*gg*.018f;
  int o=(y*W+x)*3;img[o]=c.x;img[o+1]=c.y;img[o+2]=c.z;}};
 thread a(w),b(w);a.join();b.join();fwrite(img.data(),4,img.size(),stdout);}
