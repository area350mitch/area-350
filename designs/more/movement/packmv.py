import numpy as np,json,sys
from mv import bvh
JN=['Hips','LowerBack','Spine','Spine1','Neck','Head','LeftShoulder','LeftArm','LeftForeArm','LeftHand','RightShoulder','RightArm','RightForeArm','RightHand','LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase','RightUpLeg','RightLeg','RightFoot','RightToeBase']
C={}
def load(c):
    if c not in C:
        N,G,P,par=bvh(c);ix=[N.index(n) for n in JN];D=np.einsum('fjab,jcb->fjac',G,G[0]);C[c]=(D[:,ix],P[:,0],P[0][ix],N,G,P)
    return C[c]
def rotY(a): c,s=np.cos(a),np.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def m2q(M):
    t=np.trace(M,axis1=-2,axis2=-1);q=np.empty(M.shape[:-2]+(4,))
    w=np.sqrt(np.maximum(0,1+t))/2;x=np.sqrt(np.maximum(0,1+M[...,0,0]-M[...,1,1]-M[...,2,2]))/2;y=np.sqrt(np.maximum(0,1-M[...,0,0]+M[...,1,1]-M[...,2,2]))/2;z=np.sqrt(np.maximum(0,1-M[...,0,0]-M[...,1,1]+M[...,2,2]))/2
    q[...,0]=np.copysign(x,M[...,2,1]-M[...,1,2]);q[...,1]=np.copysign(y,M[...,0,2]-M[...,2,0]);q[...,2]=np.copysign(z,M[...,1,0]-M[...,0,1]);q[...,3]=w;return q/np.linalg.norm(q,axis=-1,keepdims=True)
leg=lambda P0:P0[JN.index('LeftUpLeg')][1]-P0[JN.index('LeftFoot')][1]
def face(D): # the way the hips point
    v=D[:,0]@np.array([0,0,1.]);return np.arctan2(v[:,0],v[:,2])
def one(c,a,b,ref=-1,step=4,still=False):
    D,H,P0,*_=load(c);r=(b if ref==-1 else ref);y=np.unwrap(face(D[max(0,r-20):r+20])).mean();Y=rotY(-y);f=np.arange(a,b+1,step);f=f[f<len(D)];h=(H[f]-H[min(r,len(H)-1)]*[1,0,1])@Y.T/leg(P0)
    return dict(q=m2q(np.einsum('ab,fjbc->fjac',Y,D[f])),h=h,loop=0,stride=0,sec=len(f)*step/120)
def cyc(c,a,b,lo,hi,n):
    D,H,P0,N,G,P=load(c);ix=[N.index(x) for x in('LeftLeg','LeftFoot','RightLeg','RightFoot','LeftForeArm','LeftHand','RightForeArm','RightHand','Head')];b=min(b,len(D)-2)
    v=H[b]-H[a];ang=np.arctan2(v[0],v[2]);Y0=rotY(-ang);rel=((P-P[:,:1])@Y0.T)[:,ix].reshape(len(P),-1);best=None
    for L in range(int(lo*120),int(hi*120),1):
        for s in range(a+1,b-L-1,2):
            e=np.linalg.norm(rel[s]-rel[s+L])+3*np.linalg.norm((rel[s+1]-rel[s-1])-(rel[s+L+1]-rel[s+L-1]))
            if best is None or e<best[0]: best=(e,s,L)
    e,s,L=best;V=H[s+L]-H[s];ang=np.arctan2(V[0],V[2]);Y=rotY(-ang);f=s+L*np.arange(n)/n;q=m2q(np.einsum('ab,fjbc->fjac',Y,D[s:s+L+1]));q=np.array(q)
    def at(x): # quaternion between frames, then bend the end onto the start
        i=int(x);t=x-i;A=q[i];B=q[min(i+1,L)];B=np.where((A*B).sum(-1,keepdims=True)<0,-B,B);o=A+(B-A)*t;return o/np.linalg.norm(o,axis=-1,keepdims=True)
    E=q[L];S=q[0];o=[];hh=[]
    for k in range(n):
        u=k/n;A=at(L*u);T=np.where((S*E).sum(-1,keepdims=True)<0,-S,S)
        # what must be added by the end so the loop closes, eased over the whole cycle
        w=u;d=T-E;sg=np.where((A*E).sum(-1,keepdims=True)<0,-1,1);A=A+sg*d*w;o.append(A/np.linalg.norm(A,axis=-1,keepdims=True));x=L*u;i=int(x);h=H[s+i]+(H[s+i+1]-H[s+i])*(x-i);h=(h-H[s]-V*u)@Y.T;h[1]+=H[s][1];h+=(np.array([0,0,0]))*0;hh.append(h)
    hh=np.array(hh);hh[:,[0,2]]-=hh[:,[0,2]].mean(0);lg=leg(P0);print(c,'cycle',s,L,round(L/120,2),'s err',round(e,1),'stride/leg',round(np.hypot(V[0],V[2])/lg,2));return dict(q=np.array(o),h=hh/lg,loop=1,stride=float(np.hypot(V[0],V[2])/lg),sec=L/120)
def ping(d): d=dict(d);d['q']=np.concatenate([d['q'],d['q'][-2:0:-1]]);d['h']=np.concatenate([d['h'],d['h'][-2:0:-1]]);d['loop']=1;d['sec']*=2;return d
if __name__=='__main__':
    K=dict(walk=cyc('07_01',8,310,.85,1.35,32),run=cyc('09_01',8,140,.55,.95,24),sneak=cyc('139_31',330,1000,.9,2.6,44),crouch=cyc('136_09',280,1100,.7,1.6,32),limp=cyc('139_19',600,995,.8,1.7,36),hurt=cyc('91_26',300,1900,.9,1.8,36),
      dino=cyc('137_12',280,900,.8,2.4,44),chick=cyc('137_08',280,900,.6,2.0,36),zomb=cyc('120_22',420,1250,.8,2.2,40),
      ready=ping(one('77_16',480,650)),look=ping(one('77_01',600,1085)),flash=ping(one('77_05',60,505)),getup=one('140_01',100,660),getback=one('140_08',120,760),dinow=ping(one('137_11',2300,3500,step=5)),aturn=one('120_01',260,1180),gor=ping(one('120_02',330,1120)),sleep=one('113_08',20,1850,ref=40,step=5),yawn=one('143_30',10,368),stumble=one('104_13',60,540))
    buf=b'';H={'J':JN,'c':{}}
    for k,d in K.items():
        n=len(d['q']);H['c'][k]=dict(n=n,o=len(buf)//2,loop=d['loop'],st=round(d['stride'],3),s=round(d['sec'],3));a=np.concatenate([np.round(d['h'].clip(-7.9,7.9)*4000),np.round(d['q'].reshape(n,-1)*32000)],1).astype('<i2');buf+=a.tobytes()
    print({k:v['n'] for k,v in H['c'].items()},len(buf));h=json.dumps(H,separators=(',',':')).encode();h+=b' '*((4-(len(h)+4)%4)%4);open('moves.bin','wb').write(len(h).to_bytes(4,'little')+h+buf)
