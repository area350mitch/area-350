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
// wing: 2D polygon in x,z extruded with tapering thickness
F poly(const F(*v)[2],int n,F x,F z){F d=1e9;F s=1;for(int i=0,j=n-1;i<n;j=i++){F ex=v[j][0]-v[i][0],ez=v[j][1]-v[i][1],wx=x-v[i][0],wz=z-v[i][1],h=cl((wx*ex+wz*ez)/(ex*ex+ez*ez));F bx=wx-ex*h,bz=wz-ez*h;d=mn(d,bx*bx+bz*bz);bool a=z>=v[i][1],b=z<v[j][1],c=ex*wz>ez*wx;if((a&&b&&c)||(!a&&!b&&!c))s=-s;}return s*sqrtf(d);}
