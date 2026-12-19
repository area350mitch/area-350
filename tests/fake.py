import glob,json,base64,zlib,math,io,struct,os,re,numpy as np
from urllib.parse import urlparse,parse_qs
from PIL import Image
from scipy import ndimage as nd
fs=sorted(glob.glob('/tmp/claude-tool-results/*/*'))
F=lambda k:np.asarray(Image.open([f for f in fs if k in f][0]).convert('RGB'))
B=(-105.36,39.60,-105.28,39.67)
keys=[['uzdu5o','dut65h','djw1tf'],['3gw7ug','glczmf','10zmas'],['f4f3dr','1yydtc','k1velx'],['7ae000','rw40xp','wcrv97'],['4bv8fb','3xkchn','1yip7c']]
PH=np.vstack([np.hstack([F(k)[12:789,29:1172] for k in r]) for r in keys]);print('photo',PH.shape)
e=[F(k)[6:986,40:1160,0].astype(float)*260/255+b for k,b in(('58aef5',2040),('1nrs4a',2290),('1oa2rl',2540))]
H=np.where(e[0]<2296,e[0],np.where(e[1]<2546,e[1],e[2]));H=nd.gaussian_filter(nd.median_filter(H,3),1.0)
d=json.load(open('/home/claude/pv/evergreen.json'));LO,LA,KX,KZ=d['mid']
un=lambda s,t:np.frombuffer(zlib.decompress(base64.b64decode(s),-15),t)
def lines(q):
    c=un(q['c'],np.uint16);h=un(q['h'],np.int32).reshape(-1,2);o=un(q['d'],np.int16).reshape(-1,2);k=0;out=[]
    for i,n in enumerate(c):
        p=np.vstack([h[i],h[i]+np.cumsum(o[k:k+n-1],0)]) if n>1 else h[i:i+1];k+=n-1;p=p/10;out.append([(LO+x/KX,LA-z/KZ) for x,z in p])
    return out
RD=lines(d['roads']);RI=d['roads']['i'];RN=d['roads']['names'];BL=lines(d['blds']);BI=d['blds']['i'];PO=lines(d['ponds'])
CL=['minor','tertiary','secondary','primary','trunk']
m=lambda lo,la:((lo+180)/360,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2)
def grid(z,x,y,n):
    u=(x+(np.arange(n)+.5)/n)/2**z;v=(y+(np.arange(n)+.5)/n)/2**z;lo=u*360-180;la=np.degrees(np.arctan(np.sinh(np.pi*(1-2*v))));return np.meshgrid(lo,la)
def samp(a,lo,la,o=1):
    h,w=a.shape[:2];c=[(B[3]-la)/(B[3]-B[1])*h-.5,(lo-B[0])/(B[2]-B[0])*w-.5];f=lambda q:nd.map_coordinates(q,c,order=o,mode='mirror')
    return f(a) if a.ndim==2 else np.dstack([f(a[...,i].astype(np.float32)) for i in range(3)])
def jpg(a):b=io.BytesIO();Image.fromarray(a.clip(0,255).astype(np.uint8)).save(b,'JPEG',quality=90);return b.getvalue()
def vi(n):
    o=b''
    while True:
        c=n&127;n>>=7
        if n:o+=bytes([c|128])
        else:return o+bytes([c])
fld=lambda n,b:vi(n<<3|2)+vi(len(b))+b
def layer(name,fe):
    K=[];V=[];o=b''
    for t,p,gs in fe:
        tg=b''
        for k,v in p.items():
            if k not in K:K.append(k)
            if v not in V:V.append(v)
            tg+=vi(K.index(k))+vi(V.index(v))
        g=b'';X=Y=0;zz=lambda a:vi(a<<1 if a>=0 else (-a<<1)-1)
        for pts in gs:
            q=[pts[0]]+[b for a,b in zip(pts,pts[1:]) if a!=b]
            g+=vi(1<<3|1)+zz(q[0][0]-X)+zz(q[0][1]-Y);X,Y=q[0];g+=vi((len(q)-1)<<3|2)
            for a in q[1:]:g+=zz(a[0]-X)+zz(a[1]-Y);X,Y=a
            if t==3:g+=vi(15)
        o+=fld(2,fld(2,tg)+vi(3<<3)+vi(t)+fld(4,g))
    for k in K:o+=fld(3,k.encode())
    for v in V:o+=fld(4,fld(1,v.encode()) if isinstance(v,str) else vi(5<<3)+vi(v))
    return fld(3,vi(15<<3)+vi(2)+fld(1,name.encode())+o+vi(5<<3)+vi(4096))
import random;_r=random.Random(4)
POI=[(f'Test {n} {i}',c,u,i+1,-105.3187+_r.uniform(-.004,.006)*(1 if i<12 else 2.6),39.6331+_r.uniform(-.003,.003)*(1 if i<12 else 2.6)) for i,(n,c,u) in enumerate([('Diner','restaurant','restaurant'),('Gas','fuel','fuel'),('Coffee','cafe','cafe'),('Burgers','fast_food','fast_food'),('Books','shop','books'),('Hardware','shop','doityourself'),('Bank','bank','bank'),('Lodge','lodging','hotel'),('Pub','beer','pub'),('Library','library','library'),('Grocery','grocery','supermarket'),('Gallery','art_gallery','arts_centre')]*2)]
def mvt(z,x,y):
    T=lambda p:[(round((u*2**z-x)*4096),round((v*2**z-y)*4096)) for u,v in(m(*q) for q in p)]
    def runs(p): # split to the tile plus a small margin
        out=[];c=[];s=lambda q:-70<=q[0]<=4166 and -70<=q[1]<=4166
        for a,b in zip(p,p[1:]):
            n=max(1,int(max(abs(a[0]-b[0]),abs(a[1]-b[1]))/30))
            for k in range(n):
                P,Q=[(round(a[0]+(b[0]-a[0])*t/n),round(a[1]+(b[1]-a[1])*t/n)) for t in(k,k+1)]
                if s(P) and s(Q):
                    if c and c[-1]==P:c.append(Q)
                    else:
                        if len(c)>1:out.append(c)
                        c=[P,Q]
        if len(c)>1:out.append(c)
        return out
    tr=[];tn=[]
    for p,(n,h,r,f,v) in zip(RD,RI):
        for c in runs(T(p)):
            P={'class':CL[min(r,4)] if h>=2 else 'service'}
            if f&1:P['oneway']=1
            if f&2:P['surface']='unpaved'
            if len(set(c))>1:tr.append((2,P,[c]));RN[n] and tn.append((2,{'name':RN[n]},[c]))
    po=[(1,{'name':n,'class':c,'subclass':u,'rank':r},[T([(lo,la)])]) for n,c,u,r,lo,la in POI if all(0<=v<=4096 for v in T([(lo,la)])[0])]
    cw=lambda q:q if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))>0 else q[::-1]
    wa=[(3,{'class':'lake'},[cw(T(p)[:-1] if p[0]==p[-1] else T(p))]) for p in PO if any(0<=a<=4096 and 0<=b<=4096 for a,b in T(p))]
    pl=[(1,{'name':'Evergreen','class':'town'},[[T([(-105.3172,39.6333)])[0]]])] if 0<=T([(-105.3172,39.6333)])[0][0]<=4096 and 0<=T([(-105.3172,39.6333)])[0][1]<=4096 else []
    ring=lambda c,r,n=40:[(c[0]+math.cos(i/n*6.283)*r*(1+.25*math.sin(i*1.3)),c[1]-math.sin(i/n*6.283)*r*.8*(1+.2*math.cos(i*2.1))) for i in range(n)]
    lc=[(3,{'class':'wood'},[cw(T(ring(c,.006)))]) for c in((-105.326,39.640),(-105.31,39.627),(-105.33,39.625),(-105.305,39.643))]
    bd=[(3,{'render_height':5},[cw(T(p))]) for p in BL if len(p)>2 and z>=13 and any(-60<=a<=4156 and -60<=b<=4156 for a,b in T(p))]
    mp=[(1,{'name':'Test Peak','ele_ft':8800,'rank':1},[T([(-105.325,39.641)])])] if all(0<=v<=4096 for v in T([(-105.325,39.641)])[0]) else []
    return b''.join(layer(*l) for l in(('transportation',tr),('transportation_name',tn),('water',wa),('place',pl),('poi',po),('landcover',lc),('building',bd),('mountain_peak',mp)) if l[1])

if os.environ.get('CITY'):
    R0=random.Random(9);c0=(-105.3187,39.6331);ml=lambda x,z:(c0[0]+x/85700,c0[1]-z/111000);RD=[];RI=[];RN=[''];BL=[];BI=[];PO=[];SIG=[];STOPN=[];WAYS=[]
    XS=[-560+i*130 for i in range(10)];ZS=[-405+i*95 for i in range(10)];NX=['Arapahoe St','Jackson St','Ford St','Cheyenne St','Washington Ave','Illinois St','Maple St','Elm St','Pine St','Oak St'];NZ=[f'{8+i}th St' for i in range(10)]
    mj=lambda i:2 if i==4 else 1 if i==7 else 0
    for i,x in enumerate(XS):
        RN.append(NX[i]);RD.append([ml(x,z) for z in [-520]+ZS+[560]]);RI.append((len(RN)-1,4,[0,1,3][mj(i)],0,0))
    for j,z in enumerate(ZS):
        RN.append(NZ[j]);RD.append([ml(x,z) for x in [-700]+XS+[720]]);RI.append((len(RN)-1,4,[0,1,2][mj(j)],0,0))
    RN.append('Lookout Mountain Rd');RD.append([ml(-700,z0*1.0) for z0 in ()] or [ml(300*math.cos(t)-900,220*math.sin(t*1.7)) for t in np.linspace(0,3,30)]);RI.append((len(RN)-1,3,0,0,0))
    for i,x in enumerate(XS):
        for j,z in enumerate(ZS):
            (SIG if mj(i) and mj(j) else STOPN).append(ml(x,z))
            if i==9 or j==9:continue
            com=abs(i-4)<=1 and 2<=j<=7 or j==4 and i>2;x0,x1,z0,z1=x+14,x+116,z+13,z+82;rect=lambda a,b,c,d:[ml(a,c),ml(b,c),ml(b,d),ml(a,d)]
            if com:
                for zz,d in((z0,24),(z1-24,24)):
                    a=x0
                    while a<x1-10:w=min(x1-a,R0.choice([12,16,22,34]));BL.append(rect(a,a+w,zz,zz+d));BI.append((R0.choice([5,6,8.5,9,12,28] if i!=5 else [9,24,45,62]),1));a+=w+(0 if R0.random()<.7 else 4)
            else:
                for zz,d in((z0+5,10),(z1-15,10)):
                    for k in range(5):
                        a=x0+2+k*20
                        if R0.random()<.1:continue
                        BL.append([ml(a,zz),ml(a+14,zz),ml(a+14,zz+d),ml(a+6,zz+d),ml(a+6,zz+d+3),ml(a,zz+d+3)] if R0.random()<.5 else rect(a,a+13,zz,zz+d));BI.append((R0.choice([4.5,5,6.5,7]),0))
    gg=np.random.default_rng(3);h_,w_=600,700;P=nd.gaussian_filter(gg.random((h_,w_)),6);P=(P-P.min())/(P.max()-P.min());g2=gg.random((h_,w_));PH=np.dstack([np.where(P>.5,120+g2*20,52+g2*30),np.where(P>.5,116+g2*20,72+g2*26),np.where(P>.5,100+g2*20,44+g2*20)]).astype(np.uint8)
    yy,xx=np.mgrid[0:500,0:500];H=1700+np.maximum(0,(130-xx)*2.2)+3*np.sin(yy/40.)
    POI=[(n,c,u,k+1,*ml(x,z)) for k,(n,c,u,x,z) in enumerate([('Buffalo Rose','bar','bar',-60,-20),('Test Coffee','cafe','cafe',-20,-12),('Test Diner','restaurant','restaurant',-60,30),('Test Books','shop','books',-12,60),('Test Bank','bank','bank',-70,95),('Test Gas','fuel','fuel',100,-20)])]
cache={};log={}
def handle(route):
    u=route.request.url;h={'access-control-allow-origin':'*'}
    def ok(b,t):cache[u]=(b,t);route.fulfill(status=200,body=b,content_type=t,headers=h)
    k=urlparse(u).netloc+(' '+u.split('/services/')[1].split('/')[0] if '/services/' in u else '');log[k]=log.get(k,0)+1
    if u in cache:return ok(*cache[u])
    if 'USGSImageryOnly' in u or 'USGSTopo' in u:z,y,x=map(int,u.split('/')[-3:]);return ok(jpg(samp(PH,*grid(z,x,y,256))),'image/jpeg')
    if 'NAIPPlus' in u:
        a=[float(v) for v in re.search('bbox=([^&]+)',u)[1].split(',')];R=20037508.342789244;s=a[2]-a[0];z=round(math.log2(2*R/s));return ok(jpg(samp(PH,*grid(z,round((a[0]+R)/s),round((R-a[3])/s),512))),'image/jpeg')
    if 'elevation-tiles' in u:
        z,x,y=map(int,u[:-4].split('/')[-3:]);v=samp(H,*grid(z,x,y,256))+32768;b=io.BytesIO();Image.fromarray(np.dstack([v//256,v%256,(v%1)*256]).astype(np.uint8)).save(b,'PNG');return ok(b.getvalue(),'image/png')
    if u.endswith('/planet'):return ok(json.dumps({'tiles':['https://tiles.openfreemap.org/planet/x/{z}/{x}/{y}.pbf']}).encode(),'application/json')
    if u.endswith('.pbf'):z,x,y=map(int,u[:-4].split('/')[-3:]);return ok(mvt(z,x,y),'application/x-protobuf')
    if '/query' in u:
        q=parse_qs(urlparse(u).query);w,s,e,n=map(float,q['geometry'][0].split(','));fe=[{'type':'Feature','geometry':{'type':'Polygon','coordinates':[[list(a) for a in p]+[list(p[0])]]},'properties':{'bldg_height':round(b[0]*3.28),'bldg_type':'Commercial' if b[1] else 'Residential'}} for p,b in zip(BL,BI) if w<=p[0][0]<=e and s<=p[0][1]<=n];return ok(json.dumps({'features':fe}).encode(),'application/json')
    if 'osrm' in u:
        a,b=[tuple(map(float,c.split(','))) for c in re.search(r'driving/([^?]+)',u)[1].split(';')];return ok(json.dumps(routeg(a,b)).encode(),'application/json')
    if 'interpreter' in u and os.environ.get('CITY') and 'traffic_signals' in u:return ok(json.dumps({'elements':[{'type':'node','lon':a,'lat':b,'tags':{'highway':'traffic_signals'}} for a,b in SIG]+[{'type':'node','lon':a,'lat':b,'tags':{'highway':'stop'}} for a,b in STOPN]}).encode(),'application/json')
    if 'interpreter' in u:return ok(json.dumps({'elements':[{'tags':{'name':'x','cuisine':'american;burger','addr:housenumber':'12','addr:street':'Main Street','addr:city':'Evergreen','opening_hours':'Mo-Su 07:00-21:00','phone':'+1 303 555 0100','website':'https://example.com/'}}]}).encode(),'application/json')
    route.abort()
import heapq
G={}
for i,(p,r) in enumerate(zip(RD,RI)):
    L=sum(math.hypot((a[0]-b[0])*KX,(a[1]-b[1])*KZ) for a,b in zip(p,p[1:]));k=lambda q:(round(q[0],6),round(q[1],6));G.setdefault(k(p[0]),[]).append((k(p[-1]),L,p))
    if not r[3]&1:G.setdefault(k(p[-1]),[]).append((k(p[0]),L,p[::-1]))
def routeg(a,b):
    N=lambda q:min((c for c in G),key=lambda c:math.hypot((c[0]-q[0])*KX,(c[1]-q[1])*KZ));A,Z=N(a),N(b);D={A:0};P={};Q=[(0,A)]
    while Q:
        c,n=heapq.heappop(Q)
        if n==Z:break
        if c>D[n]:continue
        for t,l,p in G.get(n,[]):
            if c+l<D.get(t,1e18):D[t]=c+l;P[t]=(n,p);heapq.heappush(Q,(c+l,t))
    o=[];n=Z
    while n!=A and n in P:n,p=P[n];o=list(p)+o
    return {'routes':[{'geometry':{'coordinates':[list(q) for q in o]},'duration':1}]} if o else {'routes':[]}
