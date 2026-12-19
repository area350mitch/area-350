# reads a .bvh walk, finds one clean repeating step cycle, returns world rotations per joint
import numpy as np,glob
def bvh(code):
    L=open(glob.glob(f'cmu/r/data/*/{code}.bvh')[0]).read().split('\n');J=[];st=[];ch=0;k=0
    for k,l in enumerate(L):
        w=l.split()
        if not w: continue
        if w[0] in('ROOT','JOINT'): J.append(dict(n=w[1],p=st[-1] if st else -1,o=None,c=0,at=0));cur=len(J)-1
        elif w[0]=='End': cur=None
        elif w[0]=='{': st.append(cur if cur is not None else st[-1])
        elif w[0]=='}': st.pop()
        elif w[0]=='OFFSET' and cur is not None: J[cur]['o']=np.array(w[1:4],float)
        elif w[0]=='CHANNELS': J[cur]['at']=ch;J[cur]['c']=int(w[1]);ch+=int(w[1])
        elif w[0]=='MOTION': break
    D=np.array([[float(x) for x in l.split()] for l in L[k+3:] if l.strip()])
    def R(a,ax):
        a=np.radians(a);c,s=np.cos(a),np.sin(a);o=np.zeros((len(a),3,3));i,j=[(1,2),(2,0),(0,1)][ax];o[:,ax,ax]=1;o[:,i,i]=c;o[:,j,j]=c;o[:,i,j]=-s;o[:,j,i]=s;return o
    G=[];P=[]
    for j in J:
        a=j['at']+(3 if j['c']==6 else 0);l=R(D[:,a],2)@R(D[:,a+1],1)@R(D[:,a+2],0)
        if j['p']<0: G.append(l);P.append(D[:,:3])
        else: G.append(G[j['p']]@l);P.append(P[j['p']]+G[j['p']]@j['o'])
    return [j['n'] for j in J],np.array(G).transpose(1,0,2,3),np.array(P).transpose(1,0,2)
def cycle(code,lo,hi,n,blend=.2):
    N,G,P=bvh(code);ix=N.index;rel=P-P[:,:1]
    # face travel along +z
    F=len(P);v=P[F-10,0]-P[10,0];a=np.arctan2(v[0],v[2]);c,s=np.cos(-a),np.sin(-a);Y=np.array([[c,0,s],[0,1,0],[-s,0,c]]);G0=G[0].copy();P0=P[0]
    feat=(rel@Y.T)[:,[ix(x) for x in('LeftLeg','LeftFoot','RightLeg','RightFoot','LeftForeArm','LeftHand','RightForeArm','RightHand','Head')]].reshape(F,-1);best=None
    for L in range(int(lo*120),int(hi*120)):
        for s0 in range(8,F-L-2,2):
            e=np.linalg.norm(feat[s0]-feat[s0+L])+3*np.linalg.norm((feat[s0+1]-feat[s0-1])-(feat[s0+L+1]-feat[s0+L-1]))
            if best is None or e<best[0]: best=(e,s0,L)
    e,s0,L=best;print(code,'frames',F,'cycle',s0,L,'=',round(L/120,2),'s','mismatch',round(e,2))
    V=(P[s0+L,0]-P[s0,0])@Y.T;GG=[];HP=[]
    def slerp(A,B,t):
        M=A.transpose(0,2,1)@B;o=[]
        for a,m in zip(A,M):
            th=np.arccos(np.clip((np.trace(m)-1)/2,-1,1))
            if th<1e-6: o.append(a);continue
            K=(m-m.T)/(2*np.sin(th));o.append(a@(np.eye(3)+np.sin(th*t)*K+(1-np.cos(th*t))*K@K))
        return np.array(o)
    for k in range(n):
        f=s0+L*k/n;i=int(f);g=G[i];h=P[i,0]+(P[i+1,0]-P[i,0])*(f-i)
        # spread the small end-to-start difference over the whole cycle
        q=k/n-.5;j=i+L if q<0 else i-L
        if 0<=j<F: w=.5-abs(q);w=max(0,(blend-(min(k/n,1-k/n)))/blend)*.5;g=slerp(g,G[j],w);h2=P[j,0]-(P[s0+L,0]-P[s0,0])*(1 if q<0 else -1);h=h*(1-w)+h2*w
        GG.append(Y@g);HP.append(Y@h-(Y@P[s0,0])-V*k/n)
    HP=np.array(HP);HP[:,[0,2]]-=HP[:,[0,2]].mean(0);leg=P0[ix('LeftUpLeg')][1]-P0[ix('LeftFoot')][1]
    return dict(N=N,G=np.array(GG),G0=G0,P0=P0,hip=HP,hip0=P0[0][1],base=(Y@P[s0,0])[1],leg=leg,stride=np.hypot(V[0],V[2]),dur=L/120,turn=a)
if __name__=='__main__':
    for c in('07_01','07_02','08_01','16_15','35_01','39_01','02_01'): r=cycle(c,.85,1.35,30);print('  stride/leg',round(r['stride']/r['leg'],2))
    for c in('09_01','35_17','16_35'): r=cycle(c,.55,.95,24);print('  stride/leg',round(r['stride']/r['leg'],2))
