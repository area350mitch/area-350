import numpy as np, json, struct
from PIL import Image
b=open('bot.bin','rb').read();n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);T={'i2':'<i2','i1':'i1','u2':'<u2','u1':'u1','f4':'<f4'}
A={k:np.frombuffer(b,T[t],l,4+n+o) for k,(o,l,t) in h['at'].items()};names=json.load(open('bones.json'));B=h['bones'];S=.925
pos=A['pos'].reshape(-1,3)*h['ps'];nor=A['nor'].reshape(-1,3)/127.;uv=A['uv'].reshape(-1,2)/65535.;bi=A['bi'].reshape(-1,3);dom=bi[:,0]
R=np.array([[0,0,1],[0,1,0],[-1,0,0]],float)  # face +x
def mats(k):
    a=h['anim'][k];F=A[k].reshape(a['n'],B,4,3)*h['ms'];M=np.zeros((a['n'],B,4,4));M[:,:,:3,:]=F.transpose(0,1,3,2);M[:,:,3,3]=1;return M
Q=np.eye(4);Q[:3,:3]=R;Qi=np.linalg.inv(Q);AN={k:Q@mats(k)@Qi for k in('idle','walk','run')};pos=pos@R.T;nor=nor@R.T
AN['idle']=AN['idle'][::2]
allM=np.concatenate([AN['walk'][::3],AN['run'][::3],AN['idle'][::6]])
cnt=np.bincount(dom,minlength=B);cent=np.array([pos[dom==i].mean(0) if cnt[i] else [0,0,0] for i in range(B)]);ext=[pos[dom==i] for i in range(B)]
order=np.argsort(-cnt);rep=-np.ones(B,int);roots=[]
for i in order:
    if cnt[i]==0: continue
    best=None
    P=np.c_[ext[i][::max(1,len(ext[i])//30)],np.ones(len(ext[i][::max(1,len(ext[i])//30)]))]
    for r in roots:
        a=np.einsum('tij,pj->tpi',allM[:,i],P);c=np.einsum('tij,pj->tpi',allM[:,r],P);e=np.linalg.norm(a-c,axis=2).max()
        if best is None or e<best[0]: best=(e,r)
    if best and (best[0]<.022 or len(roots)>=26 and best[0]<.09): rep[i]=best[1]
    else: roots.append(i);rep[i]=i
print(len(roots),[names[r] for r in roots])
G={r:k for k,r in enumerate(roots)};grp=np.array([G[rep[d]] for d in dom]);ix=A['ix'].reshape(-1,3);nb=h['body']//3
P6=['neon','chrome','stealth','rescue','army','copper'];col=[]
for k in P6:
    im=np.asarray(Image.open(f'bot-{k}.jpg').convert('RGB').resize((512,512),Image.BOX));u=np.clip((uv*512).astype(int),0,511);col.append(im[u[:,1],u[:,0]])
C=np.concatenate(col,1).astype(np.float32);orm=np.asarray(Image.open('bot-orm.jpg').resize((512,512),Image.BOX));ao=orm[np.clip((uv[:,1]*512).astype(int),0,511),np.clip((uv[:,0]*512).astype(int),0,511),0]/255.
C*=(.45+.55*ao)[:,None]
rng=np.random.default_rng(1);K=C[rng.choice(len(C),256,False)].copy()
for _ in range(14):
    d=((C[:,None]-K[None])**2).sum(2) if len(C)<20000 else np.stack([((C-k)**2).sum(1) for k in K],1);l=d.argmin(1)
    for j in range(256):
        if (l==j).any(): K[j]=C[l==j].mean(0)
print('colour error',np.sqrt(((C-K[l])**2).mean()))
VV=[];II=[];seg=[]
for part,(t0,t1) in enumerate(((0,nb),(nb,len(ix)))):
    tr=ix[t0:t1];g3=grp[tr];tg=np.where(g3[:,1]==g3[:,2],g3[:,1],g3[:,0])
    for g in range(len(roots)):
        q=tr[tg==g]
        if not len(q): continue
        uq,inv=np.unique(q,return_inverse=True);seg.append([g,part,sum(len(x) for x in VV),len(uq),sum(len(x) for x in II),inv.size]);VV.append(uq);II.append(inv.reshape(-1))
V=np.concatenate(VV);I=np.concatenate(II);print(len(V),len(I)//3,len(seg))
def pack(k):
    M=AN[k][:,roots];return np.round(M[:,:,:3,:].transpose(0,1,3,2).reshape(-1)*8000).clip(-32767,32767).astype('<i2')
# joint spots for sitting: where the thigh and shin pieces meet the next one up, from the idle pose
M0=AN['idle'][0]
def spot(nm,top=True):
    i=names.index(nm);w=(np.c_[ext[i],np.ones(len(ext[i]))]@M0[i].T)[:,:3];y=w[:,1];k=w[y>np.quantile(y,.9)] if top else w[y<np.quantile(y,.1)];return k.mean(0).round(3).tolist()
print([(x,cnt[names.index(x)]) for x in names if 'thigh' in x or 'shin' in x or 'knee' in x or 'foot' in x or 'toe' in x])
J=dict(hip=[spot('thighL'),spot('thighR')],knee=[spot('shinL'),spot('shinR')]);print(J)
H=dict(s=S,ps=1/12000,ms=1/8000,groups=[names[r] for r in roots],seg=seg,paint=P6,joint=J,anim={k:dict(n=len(AN[k]),dur=h['anim'][k]['dur']) for k in AN},v=len(V),i=len(I))
blob=b''.join([np.round(pos[V]*12000).clip(-32767,32767).astype('<i2').tobytes(),np.round(nor[V]*127).astype('i1').tobytes(),l[V].astype('u1').tobytes()]);blob+=b'\0'*(len(blob)%2)
H['o_i']=len(blob);blob+=I.astype('<u2').tobytes()
for k in AN: H['o_'+k]=len(blob);blob+=pack(k).tobytes()
H['o_k']=len(blob);blob+=np.round(K).clip(0,255).astype('u1').tobytes()
j=json.dumps(H).encode();j+=b' '*((4-len(j)%4)%4);open('/home/claude/co/robot.bin','wb').write(struct.pack('<I',len(j))+j+blob);print(len(blob))
bw=A['bw'].reshape(-1,3)/255.
P1=np.c_[pos,np.ones(len(pos))]
for k in('idle','walk'):
    M=AN[k][3 if k=='idle' else 8];t=sum(bw[:,j,None]*np.einsum('nij,nj->ni',M[bi[:,j]],P1)[:,:3] for j in range(3));r=np.einsum('nij,nj->ni',M[np.array(roots)[grp]],P1)[:,:3];e=np.linalg.norm(t-r,axis=1)
    for g in range(len(roots)):
        q=e[grp==g]
        if np.quantile(q,.9)>.03: print(k,names[roots[g]],q.size,q.mean().round(3),q.max().round(3),'scale',np.linalg.norm(M[roots[g]][:3,0]).round(3))
M=AN['idle'][0]
for g in range(len(roots)):
    v=P1[grp==g];r=(v@M[roots[g]].T)[:,:3];print('G',names[roots[g]],len(v),r.mean(0).round(2),(r.max(0)-r.min(0)).round(2),[names[i] for i in range(B) if rep[i]==roots[g]][:8])
