/* ENGINE: maths, drawing and the truck's outside shape. The truck's cab and chassis sizes are stand-ins until measured. */
const SYSTEMS = new Proxy({}, { get: () => ({ c: '#9aa0aa' }) }), FURNITURE = [];
const PARTS = [{"id":"fueltank","sys":"engine","box":[[26,66,-22,-9,12,32]],"ext":1},{"id":"lightsext","sys":"truck","box":[[-118,-114,-1,9,12,23],[-118,-114,-1,9,70,81]],"ext":1},{"id":"solar","sys":"house","box":[[0,40,83,84.4,4.3,23.9],[0,40,83,84.4,25.9,45.5],[0,40,83,84.4,47.5,67.1],[0,40,83,84.4,69.1,88.7],[42,82,83,84.4,0,19.6],[83,123,83,84.4,0,19.6],[42,82,83,84.4,73.3,92.9],[83,123,83,84.4,73.3,92.9]],"ext":1},{"id":"condenser","sys":"heat","box":[[176,187,16,40,10,42]],"ext":1},{"id":"tires","sys":"chassis","box":[],"wheels":1,"ext":1},{"id":"rvdoor","sys":"chassis","box":[[84,109.75,0,71,93,95.2]],"ext":1},{"id":"roof","sys":"chassis","box":[[92,116,83,85,33,60]],"ext":1}];
const V = {
  sub: (a, b) => [a[0]-b[0], a[1]-b[1], a[2]-b[2]], add: (a, b) => [a[0]+b[0], a[1]+b[1], a[2]+b[2]],
  mul: (a, k) => [a[0]*k, a[1]*k, a[2]*k], dot: (a, b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
  cross: (a, b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]],
  len: a => Math.hypot(a[0], a[1], a[2]), norm: a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0]/l, a[1]/l, a[2]/l]; },
  mix: (a, b, t) => [a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t]
};
const M = { // 4x4 matrices, column by column
  id: () => [1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1],
  mul(a, b) { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c*4+r] = a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3]; return o; },
  move: (x, y, z) => [1,0,0,0, 0,1,0,0, 0,0,1,0, x,y,z,1],
  rotY: a => { const c = Math.cos(a), s = Math.sin(a); return [c,0,s,0, 0,1,0,0, -s,0,c,0, 0,0,0,1]; }, // positive = turn right
  rotZ: a => { const c = Math.cos(a), s = Math.sin(a); return [c,s,0,0, -s,c,0,0, 0,0,1,0, 0,0,0,1]; },
  rotX: a => { const c = Math.cos(a), s = Math.sin(a); return [1,0,0,0, 0,c,s,0, 0,-s,c,0, 0,0,0,1]; },
  persp(fov, asp, n, f) { const t = 1/Math.tan(fov/2); return [t/asp,0,0,0, 0,t,0,0, 0,0,(f+n)/(n-f),-1, 0,0,2*f*n/(n-f),0]; },
  ortho: (w, h, n, f) => [1/w,0,0,0, 0,1/h,0,0, 0,0,-2/(f-n),0, 0,0,-(f+n)/(f-n),1],
  look(e, t, u) { const z = V.norm(V.sub(e, t)), x = V.norm(V.cross(u, z)), y = V.cross(z, x); return [x[0],y[0],z[0],0, x[1],y[1],z[1],0, x[2],y[2],z[2],0, -V.dot(x,e),-V.dot(y,e),-V.dot(z,e),1]; },
  pt: (m, p) => [m[0]*p[0]+m[4]*p[1]+m[8]*p[2]+m[12], m[1]*p[0]+m[5]*p[1]+m[9]*p[2]+m[13], m[2]*p[0]+m[6]*p[1]+m[10]*p[2]+m[14]],
  clip: (m, p) => { const w = m[3]*p[0]+m[7]*p[1]+m[11]*p[2]+m[15]; const q = M.pt(m, p); return [q[0]/w, q[1]/w, q[2]/w, w]; },
  unRigid(m) { const t = [m[12], m[13], m[14]]; return [m[0],m[4],m[8],0, m[1],m[5],m[9],0, m[2],m[6],m[10],0, -(m[0]*t[0]+m[1]*t[1]+m[2]*t[2]), -(m[4]*t[0]+m[5]*t[1]+m[6]*t[2]), -(m[8]*t[0]+m[9]*t[1]+m[10]*t[2]), 1]; }
};
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i+2), 16) / 255);

/* A bucket you throw shapes into */
class Geo {
  constructor() { this.v = []; this.e = []; }
  tri(a, b, c, col) { const n = V.norm(V.cross(V.sub(b, a), V.sub(c, a))); for (const p of [a, b, c]) this.v.push(p[0],p[1],p[2], n[0],n[1],n[2], col[0],col[1],col[2]); return this; }
  quad(a, b, c, d, col) { this.tri(a, b, c, col); return this.tri(a, c, d, col); }
  line(a, b) { this.e.push(...a, ...b); return this; }
  loop(pts) { pts.forEach((p, i) => this.line(p, pts[(i+1) % pts.length])); return this; }
  box(x0, x1, y0, y1, z0, z1, col, edges = true) {
    const p = [[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]];
    for (const f of [[0,3,2,1],[4,5,6,7],[0,4,7,3],[1,2,6,5],[3,7,6,2],[0,1,5,4]]) this.quad(p[f[0]], p[f[1]], p[f[2]], p[f[3]], col);
    if (edges) for (const f of [[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]]) this.line(p[f[0]], p[f[1]]);
    return this;
  }
  cyl(c, r0, r1, len, ax, col, seg = 14, edges = true) {
    const at = (a, r, h) => { const u = Math.cos(a)*r, w = Math.sin(a)*r; return ax === 'y' ? [c[0]+u, c[1]+h, c[2]-w] : ax === 'x' ? [c[0]+h, c[1]+u, c[2]+w] : [c[0]+u, c[1]+w, c[2]+h]; };
    for (let i = 0; i < seg; i++) {
      const a = i/seg*Math.PI*2, b = (i+1)/seg*Math.PI*2, h = len/2;
      if (r1 > 0) this.quad(at(a,r0,-h), at(b,r0,-h), at(b,r1,h), at(a,r1,h), col); else this.tri(at(a,r0,-h), at(b,r0,-h), at(0,0,h), col);
      this.tri(at(0,0,-h), at(b,r0,-h), at(a,r0,-h), col); if (r1 > 0) this.tri(at(0,0,h), at(a,r1,h), at(b,r1,h), col);
      if (edges) { this.line(at(a,r0,-h), at(b,r0,-h)); this.line(at(a,r1,h), at(b,r1,h)); if (i % Math.ceil(seg/4) === 0) this.line(at(a,r0,-h), at(a,r1,h)); }
    }
    return this;
  }
}

const SKY_GLSL = `
uniform vec3 uTop,uHor,uGlow,uSun; uniform float uStars,uX;
float h21(vec2 p){p=mod(p,1024.);p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
vec3 sky(vec3 d){float y=max(d.y,0.);vec3 c=mix(uHor,uTop,pow(y,.55));float s=max(dot(d,uSun),0.);
 c+=uGlow*(pow(s,6.)*.35+pow(s,60.)*.5);return c;}`;

class Gfx {
  constructor(canvas) {
    const gl = this.gl = canvas.getContext('webgl2', { antialias: true, powerPreference: 'high-performance' });
    if (!gl) throw new Error('webgl2');
    this.cv = canvas;
    this.main = this.prog(`#version 300 es
      layout(location=0) in vec3 p; layout(location=1) in vec3 n; layout(location=2) in vec3 c;
      uniform mat4 uVP,uM,uSVP; uniform vec4 uWind,uPull,uWk,uWx; layout(location=3) in vec3 bw; uniform vec4 uB[57]; uniform float uSk; out vec3 w,nn,cc,lp; out vec4 sp;
      vec2 tw(vec2 v,float a){ float c=cos(a),s=sin(a); return vec2(v.x*c-v.y*s,v.x*s+v.y*c); }
      void main(){ vec3 p0=p,n0=n; if(uSk>0.){ vec4 q4=vec4(-p.z,p.y,p.x,1.); vec3 n4=vec3(-n.z,n.y,n.x); int a=int(bw.x+.5)*3,b=int(bw.y+.5)*3; vec4 r0=mix(uB[a],uB[b],bw.z),r1=mix(uB[a+1],uB[b+1],bw.z),r2=mix(uB[a+2],uB[b+2],bw.z); vec3 q5=vec3(dot(r0,q4),dot(r1,q4),dot(r2,q4)); vec3 n5=vec3(dot(r0.xyz,n4),dot(r1.xyz,n4),dot(r2.xyz,n4)); p0=vec3(q5.z,q5.y,-q5.x); n0=vec3(n5.z,n5.y,-n5.x); } else if(uWk.w>0.){ if(uWx.w>0.){ float u=max(uWk.x-p.y,0.); p0.xz+=vec2(sin(p.y*4.+uWk.z),cos(p.y*3.4+uWk.z*.8+p.x*3.))*uWx.w*u; } else { float sd=sign(p.z),in_=1.-smoothstep(uWx.z-.04,uWx.z+.04,abs(p.z)); in_*=1.-smoothstep(.42,.5,p.x); float k=smoothstep(uWk.y+.10,uWk.y-.10,p.y)*in_,h=smoothstep(uWk.x+.06,uWk.x-.16,p.y)*in_; float a2=-max(0.,cos(uWk.z)*sd)*uWk.w*1.9*k,a1=sin(uWk.z)*sd*uWk.w*h; vec2 kp=vec2(uWx.y,uWk.y),hp=vec2(uWx.x,uWk.x); p0.xy=tw(p0.xy-kp,a2)+kp; p0.xy=tw(p0.xy-hp,a1)+hp; n0.xy=tw(tw(n0.xy,a2),a1); } } vec4 q=uM*vec4(p0,1.); if(uWind.w>0.){ float up=1.-c.y; vec2 g=q.xz+uWind.xy; float s=sin(g.x*.7+uWind.z*1.7)*.6+sin(g.y*1.1+g.x*.4+uWind.z*2.9)*.4; q.xz+=vec2(.9,.4)*(s+.35)*up*uWind.w; vec2 pl=uPull.xy-q.xz; float pd=length(pl); if(pd<uPull.z) q.xz+=pl/max(pd,.05)*up*uPull.w*(1.-pd/uPull.z)*1.6; } w=q.xyz; lp=p; nn=mat3(uM)*n0; cc=c; sp=uSVP*(q+vec4(normalize(mat3(uM)*n0+vec3(0,1e-4,0))*.04,0.)); gl_Position=uVP*q; }`,
      `#version 300 es
      precision highp float; precision highp sampler2DShadow; uniform sampler2D uPhoto,uTree; uniform float uTS; uniform vec2 uOrg; uniform int uPh,uQ; uniform vec3 uLite,uEraC; uniform float uSnow,uWet,uEraK,uHolo; uniform vec3 uClear; uniform float uSm; uniform vec4 uPL[6]; uniform vec3 uPC[6]; uniform int uPN; uniform vec3 uHeadC,uRimC; uniform vec4 uWind; uniform float uFine;
      in vec3 w,nn,cc,lp; in vec4 sp; out vec4 o;
      uniform vec3 uCam,uSunC,uAmb,uGnd,uHeadP,uHeadD,uTint; uniform vec2 uFog; uniform float uWin,uAlpha,uEmit,uHead,uGloss,uTintK; uniform int uMode; uniform sampler2DShadow uShadow;
      ${SKY_GLSL}
      float shade(){ vec3 q=sp.xyz/sp.w*.5+.5; if(q.z>1.||any(lessThan(q.xy,vec2(.01)))||any(greaterThan(q.xy,vec2(.99)))) return 1.;
        if(uQ==0) return texture(uShadow,vec3(q.xy,q.z-.0008)); float s=0.,t=1./1536.; if(uQ==1){ for(int i=0;i<4;i++) s+=texture(uShadow,vec3(q.xy+(vec2(i&1,i>>1)-.5)*t*1.5,q.z-.0006)); s*=.25; vec2 e=min(q.xy,1.-q.xy); return mix(1.,s,smoothstep(.01,.08,min(e.x,e.y))); } for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++) s+=texture(uShadow,vec3(q.xy+vec2(i,j)*t*1.2,q.z-.0006)); s/=9.;
        vec2 e=min(q.xy,1.-q.xy); return mix(1.,s,smoothstep(.01,.08,min(e.x,e.y))); }
      vec3 photo(vec2 p,float dist){ vec3 c=texture(uPhoto,(lp.xz/uTS)).rgb; if(uQ==0||dist>170.){ float g=dot(c,vec3(.3,.6,.1)); return mix(vec3(g),c,.95)*vec3(1.1,1.,.86)*.92; }
        float k=smoothstep(170.,25.,dist); float lv=log2(float(textureSize(uPhoto,0).x)/uTS*5.); vec3 s=textureLod(uPhoto,lp.xz/uTS,max(lv,0.)).rgb; c=mix(c,s*.8+c*.2,k); float g=dot(c,vec3(.3,.6,.1)); c=mix(vec3(g),c,1.05)*vec3(1.08,1.,.87)*.94;
        float grn=smoothstep(-.015,.05,c.g-max(c.r,c.b*.98)+.02), n1=vn(p*.55),n2=vn(p*2.3),n3=vn(p*9.),n4=vn(p*27.); float nz=n1*.3+n2*.3+n3*.25+n4*.15; vec3 gr=c*(.62+.76*nz)*mix(vec3(1.),vec3(.95,1.06,.82),grn); float pb=smoothstep(.72,.82,n3)*(1.-grn); gr=mix(gr,gr*1.35,pb*.5*smoothstep(50.,10.,dist)); gr=max(gr,vec3(.10,.10,.065)); return mix(c,gr,k); }
      void main(){
        vec3 v=uCam-w; float dist=length(v); v/=dist; if(uClear.z>0.&&(uMode==4&&uWind.w<=0.||uPh==2)&&distance(w.xz,uClear.xy)<uClear.z) discard;
        if(uMode==3){ o=vec4(uTint,uAlpha); return; } vec3 alb=cc; bool wl=uWin>0.&&dot(nn.xz,nn.xz)>25.; float kind=0.,bw=3.; if(wl){ kind=floor(cc.r*.5+.001); alb.r=cc.r-2.*kind; float q=floor(cc.b*.5+.001); bw=max(q/16.,.6); alb.b=cc.b-2.*q; } float leaf=0.,cov=1.; if(uMode==4){ vec4 t=texture(uTree,cc.xy); if(uSm>0.){ cov=clamp((t.a-.42)/max(fwidth(t.a),.06)+.5,0.,1.); if(cov<.03) discard; } else if(t.a<.45) discard; alb=t.rgb*(.75+cc.z*.5); leaf=1.; if(uWind.w>0.){ if(dist<.9+.5*fract(cc.z*9.)) discard; vec2 gp=w.xz+uOrg; float gv=vn(gp*.35); alb=mix(vec3(dot(alb,vec3(.33))),alb,.55)*mix(vec3(1.12,1.,.72),vec3(.82,1.,.86),gv)*(.30+.95*smoothstep(0.,.8,1.-cc.y)); } } if(uMode==8){ float r=length(cc.xy); o=vec4(uTint,uAlpha*smoothstep(1.,.15,r)); return; } if(uMode==7){ if(texture(uTree,vec2(cc.x,.5+cc.y*.5)).g<.4) discard; alb=texture(uTree,vec2(cc.x,cc.y*.5)).rgb*1.08; } if(uHolo>.5&&uMode!=8){ if(uMode==4) discard; vec3 k; float fa=exp(-pow(dist/2600.,2.)); if(uPh==1){ vec2 p=(w.xz+uOrg)/40.,g=abs(fract(p-.5)-.5)/(fwidth(p)+1e-5); float l=(1.-min(min(g.x,g.y),1.)); float h=w.y/20.,q=abs(fract(h-.5)-.5)/(fwidth(h)+1e-5); k=vec3(.018,.022,.07)+vec3(.34,.24,1.)*l*.8+vec3(.1,.5,.75)*(1.-min(q,1.))*.4; } else if(uPh==3) k=vec3(.2,.78,1.); else if(uPh==2) k=vec3(.16,.3,.9)*(.45+.75*max(nn.y,0.)+.25*abs(nn.x)); else if(uPh==4) k=vec3(.05,.2,.55); else k=alb*.5+vec3(.3,.5,.6)*uTint; o=vec4(mix(vec3(.01,.012,.04),k,fa),uAlpha); return; } float lite=0.; if(uMode==5||uMode==6){ alb=texture(uTree,vec2(cc.x,cc.y*.5)).rgb*1.25+.02; lite=texture(uTree,vec2(cc.x,.5+cc.y*.5)).g; }
        vec3 n=normalize(wl?vec3(nn.x,0.,nn.z):nn); if(dot(n,v)<0.&&!((uPh==1||uTintK<0.)&&n.y>.3)) n=-n;
        float rim=pow(1.-max(dot(n,v),0.),2.2);
        if(uMode==1){ o=vec4(uTint,uAlpha*(.35+1.6*rim)*smoothstep(.3,2.2,dist)); return; }
        if(uPh==1) alb=photo(w.xz+uOrg,dist); if(uPh==1&&uFine>0.&&dist<60.){ vec2 p=w.xz+uOrg; float k=uFine*smoothstep(60.,12.,dist),e=.05;
          #define HG(q) (vn((q)*1.3)*.55+vn((q)*4.1+7.)*.30+vn((q)*11.+3.)*.15)
          float h0=HG(p),hx=HG(p+vec2(e,0.)),hz=HG(p+vec2(0.,e)); n=normalize(n+vec3(h0-hx,0.,h0-hz)*(2.6*k));
          vec2 q=p*5.5,i=floor(q),f=fract(q)-.5; float r=h21(i); vec2 c=(vec2(h21(i+3.1),h21(i+9.7))-.5)*.5; float st=smoothstep(.20+.14*r,.10,length(f-c))*step(.66,r); alb=mix(alb,vec3(.40,.37,.34)*(.6+.6*fract(r*17.)),st*k*.75); n=normalize(n+vec3(f.x-c.x,0.,f.y-c.y)*st*k*1.6);
          alb*=mix(1.,(.62+.76*vn(p*19.+h0*2.))*(.80+.4*vn(p*47.)),k*smoothstep(24.,5.,dist)); alb=mix(alb,vec3(.235,.20,.155)*(.7+.6*h0),.42*k*smoothstep(.35,.7,vn(p*.8+4.))); alb*=mix(1.,.55+.8*h0,k); alb=mix(alb,vec3(dot(alb,vec3(.33)))*vec3(.98,1.,.94),.28*k); } if(uPh==2&&!wl&&nn.y>.2){ float k=smoothstep(110.,15.,dist); vec2 p=w.xz+uOrg; if(nn.y<.985){ float r=w.y*(4.2/sqrt(max(1.-nn.y*nn.y,.05))); vec2 t=normalize(vec2(-nn.z,nn.x)+1e-4); float c=dot(p,t)*2.6+floor(r)*.5; alb*=mix(1.,(.86+.14*smoothstep(0.,.22,fract(r)))*(.86+.26*h21(vec2(floor(c),floor(r)))),k); } else alb*=.9+.2*vn(p*.6)*mix(1.,.6+.8*vn(p*9.),k); } if(uEraK>0.&&uPh>0&&uPh<4) alb=mix(alb,uEraC*(.35+dot(alb,vec3(.5))),uEraK); if(uPh==3&&uQ>0){ vec2 p=w.xz+uOrg; float k=smoothstep(90.,5.,dist); alb*=.94+.14*vn(p*.35)*vn(p*.07+9.); if(uSm>0.){ float ck=smoothstep(.010,.0,abs(vn(p*.55+3.)-.5))*step(.52,vn(p*.09)); alb*=1.-.16*ck*k; alb*=1.+(vn(p*31.)+vn(p*67.)-1.)*.20*k; } alb*=mix(1.,.93+.14*h21(floor(p*42.)),smoothstep(25.,3.,dist)); alb*=.96+.08*vn(p*vec2(1.3,1.1)+3.); alb*=mix(1.,.9+.2*vn(p*5.),k); } if(uPh==5&&nn.y>.9){ vec2 p=w.xz+uOrg; float k=smoothstep(70.,8.,dist); alb*=.93+.14*vn(p*.8)*mix(1.,.5+vn(p*8.),k); vec2 g=abs(fract(p/1.6)-.5); alb*=1.-.22*smoothstep(.48,.495,max(g.x,g.y))*k; } vec3 base=mix(alb*alb,uTint*uTint,uTintK); if(uMode==4){ if(uSm>0.&&abs(nn.y)<.5){ float f=(fract(cc.x*4.)-.5)*2.; vec2 tt=vec2(n.z,-n.x); vec3 fc=n*(dot(n,v)<0.?-1.:1.); n=normalize(vec3(tt.x*f*.95,.42,tt.y*f*.95)+fc*.5); base*=.82+.72*smoothstep(0.,.75,abs(f))*(.55+.45*(1.-cc.y)); base*=mix(vec3(1.06,1.,.82),vec3(.86,1.,1.02),fract(cc.z*7.3)); } else n=normalize(vec3(n.x*.5,.75,n.z*.5)); } if(uSnow>0.&&uPh!=4&&(uMode==0||uMode==4)){ vec2 p=w.xz+uOrg; float up=uMode==4?.42*step(.25,1.-cc.y*.9+vn(p*2.)*.3):smoothstep(.5,.85,normalize(nn).y), m=uSnow*1.7-vn(p*.45)*.55-vn(p*2.3)*.25; if(uPh==3) m=m*.75-.12; base=mix(base,vec3(.74,.79,.86),clamp(m,0.,1.)*up); } if(uWet>0.&&uPh==3) base*=1.-.45*uWet;
        float lit=0.; vec3 room=vec3(1.,.72,.36); // walls carry their height above the ground, window count and kind with them
        if(wl){ float tall=length(nn.xz)-10., u=nn.y, a=u*bw, fw=max(fwidth(a),fwidth(tall)), nr=smoothstep(.16,.03,fw), md=smoothstep(.9,.25,fw), seed=fract(dot(floor(alb*50.+.5),vec3(.917,.473,.731))); vec2 nd=floor(normalize(nn.xz)*3.+.5); vec3 rr=reflect(-v,n), rf=sky(normalize(vec3(rr.x,max(rr.y,.06)+.04,rr.z))); rf*=rf; float fres=.10+.75*pow(1.-max(dot(n,v),0.),3.);
          vec3 bk=base; bool brick=kind==1.||(kind>3.5&&seed<.75)||kind==3.; if(brick){ vec2 bq=vec2(a*4.2+floor(tall*13.)*.5,tall*13.),bf=abs(fract(bq)-.5); float mt=max(smoothstep(.43,.48,bf.x),smoothstep(.36,.45,bf.y)); bk=mix(base*(.95+.1*vn(vec2(a,tall)*1.3)),mix(base*(.78+.4*h21(floor(bq))),base*.7+.10,mt*.6),nr); } else if(kind<.5){ bk*=mix(1.,.76+.28*smoothstep(0.,.2,fract(tall*5.4)),nr); } else bk*=1.+(vn(vec2(a,tall)*9.)-.5)*.16*nr;
          bk*=.95+.08*vn(vec2(a*.35,tall*.5)+seed*40.); bk*=.78+.22*smoothstep(0.,.9,tall);
          if(kind<2.5){ if(tall<.38) bk=vec3(.30,.29,.27)*(.85+.2*vn(vec2(a,tall)*6.)); float fh=2.75,t2=tall-.15; vec2 id=vec2(floor(u),floor(t2/fh)); float r=h21(id+nd+floor(seed*97.)); vec2 q=vec2((fract(u)-.5)*bw,t2-id.y*fh-1.62); vec2 hw=vec2(r>.62?.82:.5,.66);
            if(r>.22&&t2>.3){ vec2 k=abs(q)-hw; float m=max(k.x,k.y),w=fw*.7+.004; float tr=smoothstep(.12+w,.12-w,m),gl=smoothstep(w,-w,m); if(abs(k.x)<.2&&q.y<-hw.y&&q.y>-hw.y-.16) tr=max(tr,.0); bk=mix(bk,vec3(.74,.72,.68),tr); float bar=max(smoothstep(.028+w,.028-w,abs(q.y)),r>.62?smoothstep(.035+w,.035-w,abs(q.x)):0.); float cur=smoothstep(.0,.05,abs(q.x)-hw.x*(.35+.4*fract(r*53.))); vec3 inn=mix(vec3(.02,.024,.03),vec3(.26,.24,.21),cur*step(.3,fract(r*17.))); vec3 g=mix(inn*(.4+.3*uSunC.g),rf,fres); bk=mix(bk,mix(g,vec3(.70,.68,.64),bar*md),gl); lit=gl*(1.-bar*md)*step(.5,fract(r*37.))*uHead*(.55+.45*cur); } }
          else if(kind<3.5){ float w=fw*.7+.004; float pane=abs(fract(u*2.)-.5)*bw*.5, door=step(fract(h21(vec2(floor(u),seed*31.))),.3); float fr=smoothstep(w,-w,pane-.035); fr=max(fr,smoothstep(w,-w,abs(tall-2.35)-.04)); float gl=smoothstep(.42-w,.42+w,tall+door*.35)*smoothstep(3.2+w,3.2-w,tall); float edge=abs(fract(u)-.5)*bw; float pier=smoothstep(bw*.5-.24-w,bw*.5-.24+w,edge); float z=vn(vec2(a*1.1+(v.x*n.z-v.z*n.x)*1.6,tall*1.4+v.y*2.)*1.7+seed*70.); vec3 goods=mix(vec3(.05,.045,.04),vec3(.34,.25,.16),smoothstep(.35,.8,z))*(.5+.9*h21(vec2(floor(a*1.3),floor(seed*50.)))); vec3 g=mix(goods*(.55+.25*uSunC.g),rf,fres); g=mix(g,vec3(.035,.035,.04),fr); lit=gl*(1.-pier)*(1.-fr)*(.35+.65*z)*uHead*1.1; bk=mix(bk,g,gl*(1.-pier)); }
          else if(kind<4.5){ float r=h21(vec2(floor(u),floor(tall/3.3))+seed*9.); vec2 q=vec2((fract(u)-.5)*bw,fract(tall/3.3)*3.3-1.9),k=abs(q)-vec2(.5,.55); float m=max(k.x,k.y),w=fw*.7+.004; if(r>.72&&tall>1.){ float gl=smoothstep(w,-w,m); bk=mix(bk,vec3(.5,.48,.44),smoothstep(.09+w,.09-w,m)*.8); bk=mix(bk,mix(vec3(.02,.025,.03),rf,fres),gl); lit=gl*step(.6,fract(r*37.))*uHead; } }
          else if(kind<5.5){ float w=fw*.7+.004,fy=fract(tall/3.7)*3.7; float mu=max(smoothstep(w,-w,abs(fract(u*2.)-.5)*bw*.5-.04),smoothstep(w,-w,abs(fy-1.)-.05)); vec2 id=vec2(floor(u*2.),floor(tall/3.7)); float r=h21(id+seed*9.); vec3 gg=mix(vec3(.03,.045,.06)*(1.+r),rf*mix(vec3(1.),base*2.2,.35),.28+.6*fres); vec3 sp=base*.5; bk=mix(fy<1.?mix(sp,rf,.12):gg,base*.8+.03,mu*md); bk=mix(bk,mix(gg,base,.35),1.-md); lit=(fy<1.?0.:1.)*(1.-mu)*step(.62,r)*uHead*.8; }
          else { float fh=3.4,t2=kind>6.5?tall-1.:tall; vec2 id=vec2(floor(u),floor(t2/fh)),q=vec2((fract(u)-.5)*bw,t2-id.y*fh-1.75),hw=vec2(min(bw*.33,.85),.95),k=abs(q)-hw; float r=h21(id+seed*9.+nd),m=max(k.x,k.y),w=fw*.7+.004; float gl=smoothstep(w,-w,m),sill=smoothstep(.12+w,.12-w,max(k.x-.08,abs(q.y+hw.y+.1)-.0)),lin=smoothstep(.16+w,.16-w,max(k.x-.06,abs(q.y-hw.y-.14)-.0)); if(t2>-.2){ bk=mix(bk,vec3(.50,.47,.42),max(sill,lin)); float bar=max(smoothstep(.03+w,.03-w,abs(q.y-.1)),smoothstep(.03+w,.03-w,abs(q.x))); vec3 inn=mix(vec3(.02,.024,.03),vec3(.22,.2,.17),step(.1-fract(r*13.)*1.3,q.y)*step(.35,fract(r*17.))); vec3 g=mix(inn*(.4+.3*uSunC.g),rf,fres+.06); bk=mix(bk,mix(g,vec3(.09,.09,.10),bar*md),gl); lit=gl*(1.-bar*md)*step(.6,fract(r*37.))*uHead; } }
          base=bk; }
        if(uMode==2||uMode==6){ float l=.35+.65*max(dot(n,normalize(vec3(.35,.8,.45))),0.); o=vec4(sqrt(base*(l+uEmit)+uTint*uTint*rim*.55+uLite*lite),uAlpha); return; }
        float sh=shade(); float nl=max(dot(n,uSun),0.);
        vec3 L=uSunC*nl*sh+mix(uGnd,uAmb,n.y*.5+.5);
        if(uHead>0.){ vec3 hv=w-uHeadP; float hd=length(hv); hv/=hd; float a=dot(hv,uHeadD); float spot=smoothstep(.8,.97,a); L+=uHeadC*uHead*spot*(.25+.75*max(dot(n,-hv),0.))*26./(6.+hd*.9+hd*hd*.02); }
        vec3 ps=vec3(0.); for(int i=0;i<uPN;i++){ vec3 d=uPL[i].xyz-w; float q=length(d),R=uPL[i].w; if(q>R) continue; d/=q; float f=q/R; f=1.-f*f*f*f; float at=f*f/(1.+q*q*.22); float nd=dot(n,d); nd=leaf>.5?.45+.4*max(nd,0.):max((nd+.22)/1.22,0.); L+=uPC[i]*at*nd; if(uMode==5||uGloss>0.) ps+=uPC[i]*at*pow(max(dot(reflect(-v,n),d),0.),18.)*.5; }
        vec3 c=base*(L+uEmit)+room*lit*.8+uLite*lite+ps; if(uMode==5) c+=uRimC*rim*(.35+.65*max(n.y*.5+.5,0.));
        if(uPh==4){ vec2 p=w.xz+uOrg; float q=.35/(1.+dist*.01); n=normalize(vec3((vn(p*.5)-vn(p*.5+7.3))*q*.35,1.,(vn(p*.63+31.)-vn(p*.63+4.))*q*.35)); rim=pow(1.-max(dot(n,v),0.),3.); c=vec3(.012,.026,.028)*(L+.2); } float uG=uGloss; if(uPh==3&&uWet>0.) uG=uWet*smoothstep(.35,.75,vn((w.xz+uOrg)*.5))*.75; if(uG>0.){ vec3 r=reflect(-v,n); c+=sky(vec3(r.x,abs(r.y),r.z))*sky(vec3(r.x,abs(r.y),r.z))*uG*(.15+.85*rim)+uSunC*pow(max(dot(r,uSun),0.),90.)*uG*2.*sh; }
        float f=1.-exp(-pow(max(dist-uFog.y,0.)*uFog.x,1.35)); vec3 sc=f>.015?sky(normalize(vec3(-v.x,max(-v.y,.02),-v.z))):vec3(0.);
        c=c/(1.+max(max(c.r,max(c.g,c.b))-.55,0.)*.62); o=vec4(sqrt(mix(c,sc*sc,f)),uAlpha*cov);
      }`);
    this.depth = this.prog(`#version 300 es
      layout(location=0) in vec3 p; layout(location=2) in vec3 c; out vec3 cc; uniform mat4 uVP,uM; void main(){ cc=c; gl_Position=uVP*uM*vec4(p,1.); }`, `#version 300 es
      precision mediump float; in vec3 cc; uniform sampler2D uTree; uniform int uMode; void main(){ if(uMode==4&&texture(uTree,cc.xy).a<.45) discard; }`);
    this.skyP = this.prog(`#version 300 es
      out vec2 q; void main(){ vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2)*2.-1.; q=p; gl_Position=vec4(p,.99999,1.); }`, `#version 300 es
      precision highp float; in vec2 q; out vec4 o; uniform vec3 uR,uU,uF; uniform vec4 uProj; uniform float uT; ${SKY_GLSL}
      void main(){ vec3 d=normalize(uF+uR*(q.x+uProj.z)*uProj.x+uU*(q.y+uProj.w)*uProj.y); vec3 c=sky(d);
        float s=dot(d,uSun); if(uX<.5){ c=mix(c,uGlow*1.2+.35,smoothstep(.9993,.9996,s)*step(.01,d.y));
          if(d.y>.03){ vec2 p=d.xz/(d.y+.12)*1.3+uT*.004; p=d.xz/(d.y+.16)*1.15+uT*.003; float a=0.,b=0.,m=.5; vec2 q=p; vec2 so=normalize(uSun.xz+1e-4)*.16; for(int i=0;i<5;i++){ a+=m*vn(q); b+=m*vn(q+so*(1.+float(i)*.6)); q=q*2.07+13.7; m*=.5; } float k=smoothstep(.47,.70,a)*smoothstep(.02,.16,d.y); float sh=clamp(.62+(a-b)*3.2,0.,1.); vec3 hi=min(uHor*1.02+uGlow*.55+.06,vec3(1.)), lo=mix(uHor*.78,uTop*.9+.1,.35); c=mix(c,mix(lo,hi,sh)+uGlow*pow(max(s,0.),12.)*.25*(1.-k),k*.82*(1.-uStars*.75)); } }
        if(uStars>0.&&d.y>0.){ vec2 g=vec2(atan(d.z,d.x)*60.,asin(d.y)*60.); vec2 i=floor(g); float r=h21(i); vec2 f=fract(g)-.5-(vec2(h21(i+7.),h21(i+3.))-.5)*.6; c+=uStars*step(.93,r)*smoothstep(.09,.0,length(f))*(.4+.6*fract(r*91.)); }
        o=vec4(c,1.); }`);
    this.sm = 1536; this.sTex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, this.sTex);
    gl.texStorage2D(gl.TEXTURE_2D, 1, gl.DEPTH_COMPONENT24, this.sm, this.sm);
    for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
    this.fb = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, this.fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, this.sTex, 0);
    gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    this.empty = gl.createVertexArray();
  }
  prog(vs, fs) {
    const gl = this.gl, p = gl.createProgram();
    for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(p, o); }
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
    for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = [gl.getUniformLocation(p, a.name), a.type]; }
    return { p, u };
  }
  use(P, vals) { this.gl.useProgram(P.p); this.cur = P; this.set(vals); }
  set(vals) {
    const gl = this.gl;
    for (const k in vals) { const u = this.cur.u[k]; if (!u) continue; const v = vals[k], l = u[0];
      switch (u[1]) { case gl.FLOAT_MAT4: gl.uniformMatrix4fv(l, false, v); break; case gl.FLOAT_VEC4: gl.uniform4fv(l, v); break; case gl.FLOAT_VEC3: gl.uniform3fv(l, v); break; case gl.FLOAT_VEC2: gl.uniform2fv(l, v); break; case gl.FLOAT: gl.uniform1f(l, v); break; default: gl.uniform1i(l, v); } }
  }
  /* send shapes to the graphics chip */
  mesh(geo, index) {
    const gl = this.gl, m = { n: 0, en: 0 }, data = geo.v instanceof Float32Array ? geo.v : new Float32Array(geo.v);
    m.vao = gl.createVertexArray(); gl.bindVertexArray(m.vao);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW);
    for (let i = 0; i < 3; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 36, i*12); }
    m.n = data.length / 9;
    m.bufs = [gl.getParameter(gl.ARRAY_BUFFER_BINDING)]; if (index) { gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, index.buf ||= gl.createBuffer()); if (!index.sent) { gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, index, gl.STATIC_DRAW); index.sent = true; } m.idx = index.length; }
    if (geo.e && geo.e.length) { m.evao = gl.createVertexArray(); gl.bindVertexArray(m.evao); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(geo.e), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 12, 0); m.en = geo.e.length / 3; }
    gl.bindVertexArray(null); return m;
  }
  draw(m) { const gl = this.gl; if (!m.n) return; gl.bindVertexArray(m.vao); m.idx ? gl.drawElements(gl.TRIANGLES, m.idx, gl.UNSIGNED_INT, 0) : gl.drawArrays(gl.TRIANGLES, 0, m.n); }
  edges(m) { const gl = this.gl; if (m.en) { gl.bindVertexArray(m.evao); gl.drawArrays(gl.LINES, 0, m.en); } }
}
/* TRUCK: builds your camper from sizes in inches.
   Confirmed by your tape: box inside 174 long, 93 wide, 81 high.
   Everything on the cab and chassis is a stand-in until it's measured. */
const IN = 0.0254;                       // inches to metres
const SIZE = { L: 174, W: 93, H: 81, floor: 36, cabL: 116, cabW: 78, cabH: 84, frontAxle: -80, rearAxle: 112, tireR: 15.5, tireW: 8.5, cabColor: '#f1efea', boxColor: '#f1efea' };
/* tape-measure position -> 3D position. Forward is +x, up is +y, passenger side is +z */
let MID = (SIZE.frontAxle + SIZE.rearAxle) / 2;
const at = (b, u, a) => [(MID - b) * IN, (u + SIZE.floor) * IN, (a - SIZE.W / 2) * IN];

/* cut a flat outline into triangles */
function triangulate(pts) {
  const idx = pts.map((_, i) => i), out = [];
  const area = (a, b, c) => (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]);
  let sum = 0; pts.forEach((p, i) => { const q = pts[(i+1) % pts.length]; sum += p[0]*q[1] - q[0]*p[1]; }); if (sum < 0) idx.reverse();
  let guard = 0;
  while (idx.length > 3 && guard++ < 2000) {
    for (let i = 0; i < idx.length; i++) {
      const ia = idx[(i+idx.length-1) % idx.length], ib = idx[i], ic = idx[(i+1) % idx.length], a = pts[ia], b = pts[ib], c = pts[ic];
      if (area(a, b, c) <= 1e-6) continue;
      if (idx.some(j => j !== ia && j !== ib && j !== ic && area(a,b,pts[j]) >= 0 && area(b,c,pts[j]) >= 0 && area(c,a,pts[j]) >= 0)) continue;
      out.push([ia, ib, ic]); idx.splice(i, 1); break;
    }
  }
  if (idx.length === 3) out.push([...idx]); return out;
}

function buildTruck(g) {
  const { L, W, H, floor, cabL: C, cabW, cabH: CH, tireR: R } = SIZE;
  MID = (SIZE.frontAxle + SIZE.rearAxle) / 2; const white = hex(SIZE.cabColor), boxCol = hex(SIZE.boxColor), trim = hex('#aab0ba'), dark = hex('#24222c'), glassC = hex('#1b2233'), steel = hex('#8a8f99'), black = hex('#15141a');
  const bx = (geo, b0, b1, u0, u1, a0, a1, col, edges) => { const p = at(b0, u0, a0), q = at(b1, u1, a1); return geo.box(Math.min(p[0],q[0]), Math.max(p[0],q[0]), Math.min(p[1],q[1]), Math.max(p[1],q[1]), Math.min(p[2],q[2]), Math.max(p[2],q[2]), col, edges); };
  const cy = (geo, [b, u, a, r, len, ax], col, seg) => geo.cyl(at(b, u, a), r*IN, r*IN, len*IN, ax, col, seg || 16);

  /* ---- outside shell ---- */
  const shell = new Geo(), glass = new Geo(), bits = new Geo(), glow = new Geo(), tail = new Geo();
  bx(shell, -2, L+2, -2, H+2, -2, W+2, boxCol);
  for (const a of [-2.6, W+1.6]) { bx(bits, -2, L+2, -3.5, 1, a, a+1, trim); bx(bits, -2, L+2, H-1, H+2.4, a, a+1, trim); for (const b of [-2.2, L+.2]) bx(bits, b, b+2, 0, H+2, a, a+1, trim); for (let b = 24; b < L-8; b += 24) { if (a > 0 && b > 80 && b < 112) continue; bx(bits, b, b+.5, 2, H-2, a+(a>0?-.3:.3), a+(a>0?.7:1.3)-.3, hex('#dcd9d2'), false); } }
  bx(bits, L+1.6, L+2.6, -3.5, 1, -2, W+2, trim); bx(bits, L+1.6, L+2.6, H-1, H+2.4, -2, W+2, trim); bx(bits, -2.6, -1.6, H-1, H+2.4, -2, W+2, trim);
  bx(glass, L+2, L+2.6, 50, 74, 30, 62, glassC);                                        // back window
  bx(bits, L+2, L+8, -13, -7, 4, W-4, dark);                                            // back bumper
  for (const a of [68, 84]) bx(bits, L+2.5, L+4, -4, H+6, a, a+1.4, steel, false);       // ladder
  for (let u = 4; u < H; u += 11) bx(bits, L+2.6, L+3.8, u, u+1.2, 68, 85, steel, false);
  for (const a of [4, 38, 46, 54, 87]) bx(glow, -3, -1.8, H-3.5, H-1.8, a, a+4, hex('#ffb45a'), false);
  for (const a of [1, W-8]) bx(tail, L+2, L+3, 2, 8, a, a+7, hex('#e0222e'), false);

  /* the cab: a side outline stretched across, narrowing toward the roof and nose */
  const ax = -SIZE.frontAxle, arch = R + 4, side = [];
  const curve = (p0, p1, p2, n) => { for (let i = 1; i <= n; i++) { const t = i/n, k = 1-t; side.push([k*k*p0[0]+2*k*t*p1[0]+t*t*p2[0], k*k*p0[1]+2*k*t*p1[1]+t*t*p2[1]]); } };
  side.push([2,19],[2,CH-4]); curve([2,CH-4],[3,CH],[10,CH],3); side.push([42,CH-1]); curve([42,CH-1],[54,CH-2],[59,CH-8],3); side.push([86,56]);
  curve([86,56],[102,54],[C-4,48],4); curve([C-4,48],[C,46],[C,41],3); side.push([C-1,21]);
  const s0 = Math.asin((19-R)/arch); for (let i = 0; i <= 12; i++) { const q = s0 + (Math.PI-2*s0)*i/12; side.push([ax+Math.cos(q)*arch, R+Math.sin(q)*arch]); }
  const lean = h => 1 - Math.max(0, h-52)/(CH-52)*.13, nose = f => 1 - Math.max(0, f-90)/240;
  const half = cabW/2, mid = W/2, on = (s, f, h, out = 0) => at(-f, h-floor, mid + s*(half*lean(h)*nose(f)+out));
  for (const [i, j, k] of triangulate(side)) { shell.tri(on(1,...side[i]), on(1,...side[k]), on(1,...side[j]), white); shell.tri(on(-1,...side[i]), on(-1,...side[j]), on(-1,...side[k]), white); }
  side.forEach((p, i) => { const q = side[(i+1) % side.length]; const inArch = i > side.length-14; shell.quad(on(-1,...p), on(1,...p), on(1,...q), on(-1,...q), inArch ? dark : white); for (const s of [-1, 1]) shell.line(on(s,...p), on(s,...q)); });
  for (const p of [[2,CH-4],[59,CH-8],[86,56],[C,41],[C-1,21]]) shell.line(on(-1,...p), on(1,...p));
  const sideQuad = (geo, s, pts, col, out) => { const q = pts.map(p => on(s,...p,out)); s > 0 ? geo.quad(q[0],q[3],q[2],q[1],col) : geo.quad(q[0],q[1],q[2],q[3],col); geo.loop(q); };
  for (const s of [-1, 1]) {
    sideQuad(glass, s, [[10,57],[10,78],[40,78],[40,57]], glassC, .35); sideQuad(glass, s, [[42,57],[42,78],[52,78],[74,57]], glassC, .35);
    for (const l of [[[7,24],[7,81]],[[7,81],[53,81]],[[53,81],[79,56]],[[79,56],[57,48]],[[57,48],[56,24]],[[56,24],[7,24]]]) { const a = on(s,...l[0],.4), b = on(s,...l[1],.4); shell.line(a, b); const d = V.mul(V.norm(V.cross(V.sub(b,a),[0,0,1])), .006); bits.quad(V.sub(a,d), V.sub(b,d), V.add(b,d), V.add(a,d), hex('#b9b6b0')); }
    const hA = on(s,13,50,1); bits.box(hA[0]-.08, hA[0]+.08, hA[1]-.02, hA[1]+.02, hA[2]-.02, hA[2]+.02, dark);
    const m = [-74, 60-floor, mid + s*half*lean(60)]; bx(bits, m[0]-2, m[0]+2, m[1], m[1]+15, m[2]+s*5, m[2]+s*13, dark); bx(bits, m[0]-.6, m[0]+.6, m[1]+3, m[1]+4, m[2], m[2]+s*5, dark, false);
    bx(glow, -C-1, -C+2, 35-floor, 44-floor, mid+s*22, mid+s*32, hex('#fff3d0')); bx(bits, -C-.8, -C+3, 35-floor, 44-floor, mid+s*32.3, mid+s*35, hex('#e88a2a'));
    bx(bits, -64, -8, 12-floor, 14-floor, mid+s*36, mid+s*41, dark);                      // step
  }
  const front = (f, h, k) => { const p = on(1, f, h); return [p[0]+.012, p[1]+.012, p[2]*k]; };
  glass.quad(front(61,76,-.88), front(61,76,.88), front(84.5,58,.9), front(84.5,58,-.9), glassC); glass.loop([front(61,76,-.88), front(61,76,.88), front(84.5,58,.9), front(84.5,58,-.9)]);
  bx(bits, -C-.6, -C+2, 34-floor, 45-floor, mid-21, mid+21, black); for (const h of [36, 38.6, 41.2, 43.6]) bx(bits, -C-1.1, -C, h-floor, h+.8-floor, mid-21, mid+21, trim, false);
  bx(bits, -C-1.2, -C, 38-floor, 41.5-floor, mid-4.5, mid+4.5, hex('#2d4f93'), false);
  bx(bits, -C-7, -C, 20-floor, 29-floor, mid-38, mid+38, hex('#c3c6cc')); bx(bits, -C-7.3, -C-6.9, 22-floor, 28-floor, mid-6, mid+6, white, false);

  /* ---- frame under the truck ---- */
  const frame = new Geo();
  for (const a of [mid-17, mid+17]) bx(frame, -C+6, L+2, -14, -7, a-1.5, a+1.5, dark);
  for (let b = -90; b < L; b += 33) bx(frame, b, b+3, -13, -8, mid-17, mid+17, dark);
  cy(frame, [ax*-1, R-floor, mid, 2, 58, 'z'], dark); cy(frame, [SIZE.rearAxle, R-floor, mid, 3, 60, 'z'], dark); cy(frame, [SIZE.rearAxle, R-floor, mid, 7, 11, 'z'], dark); cy(frame, [44, -13, mid, 2, 118, 'x'], steel, 8);
  for (const a of [-1, W-3]) { bx(frame, SIZE.rearAxle-20, SIZE.rearAxle-19, -26, -3, a, a+4, black, false); bx(frame, SIZE.rearAxle+21, SIZE.rearAxle+22, -28, -3, a, a+4, black, false); }

  /* ---- one wheel, reused ---- */
  const wheel = new Geo(), r = R*IN, w = SIZE.tireW*IN;
  wheel.cyl([0,0,0], r, r, w, 'z', black, 26); wheel.cyl([0,0,0], r*.6, r*.6, w+.012, 'z', hex('#d5d8de'), 18); wheel.cyl([0,0,0], r*.24, r*.22, w+.05, 'z', steel, 10);
  for (let i = 0; i < 8; i++) { const q = i*Math.PI/4; wheel.cyl([Math.cos(q)*r*.42, Math.sin(q)*r*.42, 0], r*.07, r*.07, w+.02, 'z', dark, 6, false); }
  const wheels = [[SIZE.frontAxle, mid-34, 1], [SIZE.frontAxle, mid+34, 1], [SIZE.rearAxle, mid-41, 0], [SIZE.rearAxle, mid-30.5, 0], [SIZE.rearAxle, mid+30.5, 0], [SIZE.rearAxle, mid+41, 0]].map(([b, a, steer]) => ({ p: at(b, R-floor, a), steer }));

  /* ---- furniture, so you know where you are in x-ray ---- */
  const furn = new Geo(); for (const f of FURNITURE) bx(furn, ...f, trim);

  /* ---- one shape per part in data.js ---- */
  const REAL = { solar:'#1d2f5c', condenser:'#e8e6e0', rvdoor:'#fbfaf6', roof:'#c9d4dc', fueltank:'#2b2a31', lightsext:'#fff3d0' };
  const parts = PARTS.map(p => {
    const geo = new Geo(), col = hex(REAL[p.id] || SYSTEMS[p.sys].c), boxes = [];
    for (const b of p.box || []) { bx(geo, ...b, col); boxes.push([at(b[0], b[2], b[4]), at(b[1], b[3], b[5])]); }
    for (const c of p.cyl || []) { cy(geo, c, col); const q = at(c[0], c[1], c[2]), e = [0,1,2].map(i => ('xyz'[i] === c[5] ? c[4]/2 : c[3]) * IN); boxes.push([V.sub(q, e), V.add(q, e)]); }
    if (p.wheels) for (const k of wheels) boxes.push([V.sub(k.p, [r, r, w/2]), V.add(k.p, [r, r, w/2])]);
    if (p.id === 'solar') for (const b of p.box) { for (let i = 1; i < 6; i++) bx(geo, b[0]+i*6.67-.15, b[0]+i*6.67+.15, 84.4, 84.5, b[4], b[5], hex('#8fa0c8'), false); for (let i = 1; i < 3; i++) bx(geo, b[0], b[1], 84.4, 84.5, b[4]+i*6.5-.15, b[4]+i*6.5+.15, hex('#8fa0c8'), false); }
    if (p.id === 'condenser') cy(geo, [187.3, 28, 22, 9, .8, 'x'], dark, 20);
    if (p.id === 'rvdoor') { bx(geo, 88, 106, 42, 60, 95.2, 95.6, glassC); bx(geo, 105.5, 108, 34, 37, 95.2, 97, dark, false); }
    const lo = [1e9,1e9,1e9], hi = [-1e9,-1e9,-1e9]; for (const q of boxes) { for (const s of q) for (let i = 0; i < 3; i++) { lo[i] = Math.min(lo[i], s[i]); hi[i] = Math.max(hi[i], s[i]); } }
    const bb = boxes.map(([a, b]) => [[0,1,2].map(i => Math.min(a[i], b[i])), [0,1,2].map(i => Math.max(a[i], b[i]))]);
    return { p, mesh: g.mesh(geo), boxes: bb, center: V.mul(V.add(lo, hi), .5), pin: V.mul(V.add(bb[0][0], bb[0][1]), .5), size: V.len(V.sub(hi, lo)), color: hex(SYSTEMS[p.sys].c) };
  });
  return { shell: g.mesh(shell), glass: g.mesh(glass), bits: g.mesh(bits), glow: g.mesh(glow), tail: g.mesh(tail), frame: g.mesh(frame), wheel: g.mesh(wheel), wheels, furn: g.mesh(furn), parts };
}
const TIMES = {
  day:    { top: [.2,.42,.78],  hor: [.74,.84,.93], glow: [.45,.42,.3], sunC: [2.05,1.95,1.7], amb: [.5,.6,.8],   gnd: [.34,.31,.27], stars: 0, sun: [.5,.72,.45], head: 0 },
  sunset: { top: [.24,.3,.52],  hor: [.95,.7,.5],   glow: [.9,.5,.2],   sunC: [2.4,1.55,.9],   amb: [.46,.46,.62], gnd: [.32,.25,.22], stars: .1, sun: [-.75,.32,.5], head: .35 },
  night:  { top: [.015,.025,.07], hor: [.09,.12,.2], glow: [.16,.17,.22], sunC: [.2,.25,.4],   amb: [.1,.12,.2],   gnd: [.05,.05,.07], stars: 1, sun: [.4,.6,-.7], head: 1 } };
function treeArt() { // paints three pine trees, branch by branch, dark inside and light at the tips
  const c = document.createElement('canvas'); c.width = 1536; c.height = 1024; const x = c.getContext('2d'); let sd = 7; const R = () => (sd = (sd*16807)%2147483647)/2147483647; x.lineCap = 'round';
  for (let t = 0; t < 3; t++) { const cx = 256+t*512, w0 = [172, 212, 140][t], bare = [100, 190, 64][t], H = 1024; const g = x.createLinearGradient(cx-12, 0, cx+12, 0); g.addColorStop(0, '#2e2219'); g.addColorStop(.6, '#5b4534'); g.addColorStop(1, '#3a2b20'); x.fillStyle = g; x.beginPath(); x.moveTo(cx-13, H); x.lineTo(cx-2, 40); x.lineTo(cx+2, 40); x.lineTo(cx+13, H); x.fill();
    for (let y = H-bare; y > 22; y -= 8.5) { const f = (H-bare-y)/(H-bare-22), w = w0*Math.pow(1-f, .82)*(.66+R()*.5)+9; for (let k = 0; k < 5; k++) { const s = k%2 ? 1 : -1, L = w*(.3+R()*.75), dr = L*(.22+R()*.2)+4, y0 = y+(R()-.5)*14, deep = k < 2 ? .42 : .72+R()*.34; for (let q = 4; q < L; q += 3) { const a = q/L, px = cx+s*q, py = y0+dr*a*a-L*.05*Math.sin(a*3.1), n = 2; for (let m = 0; m < n; m++) { const l = deep*(.62+.5*a)+(R()-.5)*.22, hang = (R()*.9-.15), nl = (11+R()*10)*(1-a*.45); x.strokeStyle = `rgb(${Math.max(0, 50*l+10*a)|0},${Math.max(0, 78*l+8*a)|0},${Math.max(0, 46*l+2*a)|0})`; x.lineWidth = 1.7+R(); x.beginPath(); x.moveTo(px, py); x.quadraticCurveTo(px+s*nl*.5, py+hang*nl*.4, px+s*nl*(.5+R()*.4), py+hang*nl); x.stroke(); } } } } }
  return c;
}
function texOf(img, wrapMip = true) { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE5); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); const a = gl.getExtension('EXT_texture_filter_anisotropic'); if (a) gl.texParameterf(gl.TEXTURE_2D, a.TEXTURE_MAX_ANISOTROPY_EXT, 8); return t; }

/* Other files add themselves to the game here. */
const HOOK = { tick: [], shadow: [], draw: [], glass: [], action: [], cam: null, realm: null }, FX = { snow: 0, wet: 0, grip: 1, night: 0, lock: false }, ERA = { k: null, tint: [0, 0, 0], amt: 0, noCity: false };
