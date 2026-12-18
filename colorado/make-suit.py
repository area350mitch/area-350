import json,struct,gzip,base64,numpy as np
from PIL import Image
from suit_read import iqm,q2m
X='src2/xonotic_xonotic-data.pk3dir/';m=iqm(X+'models/player/erebus.iqm')
J=m['J'];names=[j[0] for j in J];G=[]
for n,p,v in J: l=q2m(v[:3],v[3:7],v[7:10]);G.append(G[p]@l if p>=0 else l)
JP=np.array([g[:3,3] for g in G]);P=m['pos'].astype(float);N=m['nor'].astype(float);i=names.index
toe=JP[i('toe_L')]-JP[i('foot_L')];fy=np.sign(toe[1]);print('toe dir',toe,'head',JP[i('head')],'handL',JP[i('hand_L')],'zmin',P[:,2].min(),P[:,2].max())
# to: x = his left, y = up, z = forward  (proper rotation)
R=np.array([[-fy,0,0],[0,0,1],[0,fy,0]],float);print('det',np.linalg.det(R))
H0=P[:,2].max()-P[:,2].min();S=1.88/H0;z0=P[:,2].min()
f=lambda a:((a-[0,0,z0])*S)@R.T
P=f(P);N=N@R.T;N/=np.linalg.norm(N,axis=1,keepdims=True);JP=f(JP)
for n in('upperleg_L','lowerleg_L','foot_L','toe_L','knee_L','leg_L','spine1','spine2','spine4','neck','head','shoulder_L','upperarm_L','forearm_L','hand_L','Bone','Bone.001','Bone.012'): print(n,JP[i(n)].round(3),end=' ; ')
print()
for s in 'LR':
    for k in('foot_','leg_'): JP[i(k+s)]=JP[i(k+s)]*[1,0,0]+[0,.1,-.055]
def ax(a,d):
    a=np.array(a,float);a/=np.linalg.norm(a);t=np.radians(d);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);M=np.eye(4);M[:3,:3]=np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K;return M
def about(p,M): T=np.eye(4);T[:3,3]=p;U=np.eye(4);U[:3,3]=-np.array(p);return T@M@U
# segment of every joint and the new parent chain (the file hangs feet off helper joints)
par={'spine1':None,'hip':None}
CH={'spine2':'spine1','spine3':'spine2','spine4':'spine3','neck':'spine4','head':'neck'}
for s in 'LR': CH.update({f'upperleg_{s}':'spine1',f'lowerleg_{s}':f'upperleg_{s}',f'foot_{s}':f'lowerleg_{s}',f'toe_{s}':f'foot_{s}',f'shoulder_{s}':'spine4',f'upperarm_{s}':f'shoulder_{s}',f'forearm_{s}':f'upperarm_{s}',f'hand_{s}':f'forearm_{s}'})
fing={}
for n,p,_ in J:
    if n.startswith('Bone'):
        c=i(n)
        while not names[c].startswith('hand'): c=J[c][1]
        root=names[c];CH[n]=names[p];fing[n]=root[-1]
ALIAS={'master':'spine1','hip_L':'spine1','hip_R':'spine1','leg_L':'foot_L','leg_R':'foot_R','knee_L':'lowerleg_L','knee_R':'lowerleg_R','bip01 r hand':'hand_R'}
side={'L':np.sign(JP[i('upperarm_L')][0]),'R':np.sign(JP[i('upperarm_R')][0])};print(side)
thumb=lambda n:abs(JP[i(n)][1]-0)>=0 and n in('Bone.012','Bone.013','Bone.014','Bone.027','Bone.028','Bone.029')
TW=56;FC=22
def globs(rot,root=np.eye(4)):
    g={'spine1':root@about(JP[i('spine1')],rot.get('spine1',np.eye(4)))};todo=dict(CH)
    while todo:
        for k,p in list(todo.items()):
            if p in g: g[k]=g[p]@about(JP[i(k)],rot.get(k,np.eye(4)));del todo[k]
    return np.array([g[ALIAS.get(n,n)] if ALIAS.get(n,n) in g else g['spine1'] for n in names])
bi=m['bi'].astype(int);bw=m['bw']/m['bw'].sum(1,keepdims=True)
def skin(M,sel=slice(None)): return np.einsum('vk,vkab,vb->va',bw[sel],M[bi[sel]],np.c_[P[sel],np.ones(len(P))[sel]])[:,:3]
feet=np.where(np.isin([ALIAS.get(names[b],names[b]) for b in bi[np.arange(len(bi)),bw.argmax(1)]],['foot_L','foot_R','toe_L','toe_R']))[0]
FW=[0,0,1];UP=[0,1,0];SD=[1,0,0]
def pose(hip,knee,foot,toe,arm,elbow,lean=0,twist=0,ptw=0,out=78,head=0,sway=0,breath=0,ground=True,lift=0,feetout=0,tight=0):
    """angles in degrees; pairs are (L,R). hip + = leg forward, knee + = bent, foot = pitch from level (+ toe up), arm + = forward"""
    r={};X=lambda d:ax(SD,d)   # + about x-left... forward pitch
    r['spine1']=ax(UP,ptw)@ax(FW,sway)@X(lean*.35)
    for k,w in(('spine2',.3),('spine3',.2),('spine4',.15)): r[k]=ax(UP,(twist-ptw)*.4)@X(lean*w+breath*w)@ax(FW,-sway*.45)
    r['neck']=ax(UP,-twist*.6)@X(-lean*.5+head*.4);r['head']=ax(UP,-twist*.4)@X(-lean*.4+head*.6)
    base=lean*.35
    for q,s in enumerate('LR'):
        sd=side[s];r[f'upperleg_{s}']=ax(UP,-ptw)@ax(FW,-sway+sd*(-tight))@ax(UP,sd*feetout)@X(-hip[q]-base);r[f'lowerleg_{s}']=X(knee[q]);r[f'foot_{s}']=X(-foot[q]-(knee[q]-hip[q]));r[f'toe_{s}']=X(-toe[q])
        r[f'shoulder_{s}']=ax(FW,-sd*6);r[f'upperarm_{s}']=X(-arm[q])@ax(FW,-sd*out)@ax(SD,0);r[f'forearm_{s}']=ax(UP,-sd*elbow[q])@ax(SD,TW*.45);r[f'hand_{s}']=ax(SD,TW*.55)
    for n,s in fing.items(): r[n]=ax(FW,-side[s]*(FC if not thumb(n) else 0))@(ax(UP,-side[s]*14) if thumb(n) else np.eye(4))
    M=globs(r);y=skin(M,feet)[:,1].min() if ground else 0
    T=np.eye(4);T[1,3]=-y+lift;return T@M
g=lambda t,c,w:np.exp(-(((t-c+.5)%1-.5)/w)**2)
def walk(t):
    A=[(t)%1,(t+.5)%1];hip=[25*np.cos(2*np.pi*a)+4 for a in A];kn=[7+12*g(a,.14,.08)+54*g(a,.73,.12) for a in A];ft=[16*g(a,0,.07)-38*g(a,.62,.09) for a in A];to=[30*g(a,.58,.07) for a in A]
    ar=[-22*np.cos(2*np.pi*a)-2 for a in A];el=[20-9*np.cos(2*np.pi*a) for a in A];c=np.cos(2*np.pi*t)
    return pose(hip,kn,ft,to,ar,el,lean=4,twist=-5*c,ptw=5*c,sway=1.5*np.sin(2*np.pi*t),out=80)
def run(t):
    A=[t%1,(t+.5)%1];hip=[41*np.cos(2*np.pi*(a-.03))+14 for a in A];kn=[20+22*g(a,.1,.09)+82*g(a,.68,.15) for a in A];ft=[8*g(a,0,.08)-55*g(a,.55,.16) for a in A];to=[25*g(a,.38,.07) for a in A]
    ar=[-38*np.cos(2*np.pi*a)-6 for a in A];el=[88-14*np.cos(2*np.pi*a) for a in A];c=np.cos(2*np.pi*t)
    return pose(hip,kn,ft,to,ar,el,lean=15,twist=-11*c,ptw=8*c,out=76,lift=.05*(1-abs(np.cos(2*np.pi*(t-.2))))**1)
def idle(t):
    s=np.sin(2*np.pi*t);return pose((3,0),(5,4),(0,0),(0,0),(2+1.5*s,3-1.5*s),(13+2*s,14+1.5*s),lean=0,breath=-2.5*s,sway=.8*np.sin(2*np.pi*t+1),out=71,feetout=8,tight=-2)
def sit(t): s=np.sin(2*np.pi*t);return pose((84,84),(84,84),(0,0),(0,0),(34,34),(52,52),lean=4,breath=-2*s,out=70,ground=False,feetout=10,tight=-4)
AN=dict(idle=([idle(k/48) for k in range(48)],5.2),walk=([walk(k/30) for k in range(30)],1.1),run=([run(k/24) for k in range(24)],.7),sit=([sit(k/16) for k in range(16)],5.2))
# one picture sheet: suit on the left half, helmet on the right half
uv=m['uv'].astype(float).copy();ixs=[];seen=np.zeros(len(uv),bool)
for n,mt,t in m['M']:
    t=np.asarray(t).astype(int);u=np.unique(t);h='shadow' in mt or n=='erebus.001';assert not seen[u].any();seen[u]=1;uv[u,0]=uv[u,0]*.5+(.5 if h else 0);ixs.append(t[:,[0,2,1]]);print(n,uv[u].min(0),uv[u].max(0))
ix=np.concatenate(ixs)
if __name__=='__main__':
    def T(k,mode='RGB'):
        o=Image.new(mode,(2048,1024))
        for x,n in((0,'erebus'),(1024,'shadowhead')): 
            q=Image.open(f'{X}textures/{n}{k}.tga').convert(mode).resize((1024,1024),Image.LANCZOS);o.paste(q,(x,0))
        return o
    col=T('');nor=T('_norm');gl=T('_glow').convert('L');gs=T('_gloss').convert('L')
    col.save('suit-col.jpg',quality=88);nor.save('suit-nor.jpg',quality=88);print('gloss',np.asarray(gs).mean(),'glow max',np.asarray(gl).max())
    r=np.clip(235-np.asarray(gs).astype(int)*1.1,70,235).astype('u1');Image.merge('RGB',(gl,Image.fromarray(r),Image.fromarray((np.asarray(gs)//2).astype('u1')))).save('suit-mix.jpg',quality=88,subsampling=0)
    o=Image.new('RGB',(1024,1024));o.paste(col.resize((1024,512),Image.LANCZOS),(0,0));o.paste(gl.resize((1024,512),Image.LANCZOS).convert('RGB'),(0,512));o.save('suit-game.jpg',quality=88)
    used=sorted({int(b) for b in np.unique(bi[bw>.02])});mp={b:k for k,b in enumerate(used)};o3=np.argsort(-bw,1)[:,:3];b3=np.take_along_axis(bi,o3,1);w3=np.take_along_axis(bw,o3,1);w3/=w3.sum(1,keepdims=True);b3=np.where(w3>.02,b3,b3[:,:1]);b3=np.vectorize(mp.get)(b3).astype('u1');w=np.round(w3*255);w[:,0]+=255-w.sum(1)
    hd=[1 if names[b] in('head',) else 0 for b in used];hi=i('head')
    parts=[('pos','i2',np.round(P*12000).astype('<i2')),('nor','i1',np.round(N*127).astype('i1')),('uv','u2',np.round(uv*65535).astype('<u2')),('bi','u1',b3),('bw','u1',w.astype('u1')),('ix','u2',ix.astype('<u2'))]
    for k,(F,d) in AN.items():
        F=np.array(F);parts+=[(k,'i2',np.round(F[:,used][:,:,:3,:].transpose(0,1,3,2).reshape(-1)*8000).clip(-32767,32767).astype('<i2')),(k+'H','f4',np.array([(M[hi]@np.r_[JP[hi],1])[:3] for M in F],'<f4'))]
    h=dict(n=len(P),body=int(ix.size),glow=0,bones=len(used),heads=hd,ps=1/12000,ms=1/8000,anim={k:dict(n=len(F),dur=d) for k,(F,d) in AN.items()},at={});buf=b''
    for n,t,a in parts:
        while len(buf)%4: buf+=b'\0'
        h['at'][n]=[len(buf),int(a.size),t];buf+=a.tobytes()
    H=json.dumps(h).encode();H+=b' '*((4-len(H)%4)%4);B=len(H).to_bytes(4,'little')+H+buf;open('suit.bin','wb').write(B);open('suit.txt','w').write(base64.b64encode(gzip.compress(B,9)).decode());print(len(B),len(open('suit.txt').read()),len(used))
    import sys
    # check pictures
    import base64 as b6,os;from w import *
    u=lambda p:'data:image/jpeg;base64,'+b6.b64encode(open(p,'rb').read()).decode();gl.convert('RGB').save('/tmp/gl.jpg')
    L=[]
    for k,f in (('idle',0),('walk',0),('walk',4),('walk',8),('walk',15),('walk',22),('run',0),('run',4),('run',8),('run',12),('run',16),('sit',0)):
        M=AN[k][0][f];Q=skin(M);NN=np.einsum('vk,vkab,vb->va',bw,M[bi][:,:,:3,:3],N);json.dump(dict(pos=Q.round(4).ravel().tolist(),nor=NN.round(3).ravel().tolist(),uv=uv.ravel().tolist(),parts=[dict(ix=ix[:,[0,2,1]].ravel().tolist(),map=u('suit-col.jpg'),norm=u('suit-nor.jpg'),glow=u('/tmp/gl.jpg'))]),open(f'c2/z{k}{f}.json','w'));L.append((f'c2/z{k}{f}.json',dict(a=.35 if k=='idle' else 1.2,g=0x35f2ff)))
    sheet(shots(L),'/tmp/su.png')
