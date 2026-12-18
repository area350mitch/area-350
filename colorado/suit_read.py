# posed mesh from iqm/iqe -> json for the viewer
import struct,sys,json,base64,numpy as np,cv2,shlex,re,os
def q2m(p,q,s):
    x,y,z,w=np.array(q)/ (np.linalg.norm(q) or 1);M=np.eye(4)
    R=np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
    M[:3,:3]=R*np.array(s);M[:3,3]=p;return M
def iqm(f):
    b=open(f,'rb').read();h=struct.unpack('<27I',b[16:124])
    k='version filesize flags ntext otext nmesh omesh nva nvert ova ntri otri oadj njoint ojoint npose opose nanim oanim nframe nfch oframe obounds ncom ocom next oext'.split();H=dict(zip(k,h))
    tx=lambda o:b[H['otext']+o:b.index(b'\0',H['otext']+o)].decode('latin1')
    V={}
    for i in range(H['nva']):
        t,fl,fm,sz,of=struct.unpack_from('<5I',b,H['ova']+i*20);dt={0:'i1',1:'u1',2:'<i2',3:'<u2',4:'<i4',5:'<u4',7:'<f4'}[fm];a=np.frombuffer(b,dt,H['nvert']*sz,of).reshape(-1,sz);V[t]=a
    T=np.frombuffer(b,'<u4',H['ntri']*3,H['otri']).reshape(-1,3)
    M=[]
    for i in range(H['nmesh']):
        n,m,fv,nv,ft,nt=struct.unpack_from('<6I',b,H['omesh']+i*24);M.append((tx(n),tx(m),T[ft:ft+nt]))
    J=[]
    for i in range(H['njoint']):
        n,p=struct.unpack_from('<Ii',b,H['ojoint']+i*48);v=struct.unpack_from('<10f',b,H['ojoint']+i*48+8);J.append((tx(n),p,v))
    fr=np.frombuffer(b,'<u2',H['nframe']*H['nfch'],H['oframe']).reshape(H['nframe'],-1);P=[struct.unpack_from('<iI20f',b,H['opose']+i*88) for i in range(H['npose'])]
    def frame(f):
        d=fr[f];c=0;o=[]
        for p in P:
            v=[]
            for k in range(10):
                x=p[2+k]
                if p[1]>>k&1: x+=d[c]*p[12+k];c+=1
                v.append(x)
            o.append(v)
        return o
    return dict(pos=V[0],uv=V[1],nor=V.get(2),bi=V[4],bw=V[5]/255.,M=M,J=J,frame=frame)
def iqe(f,want):
    J=[];pq=[];M=[];vp=[];vt=[];vn=[];vb=[];cur=None;base=0;A={};an=None;fr=None
    for L in open(f,encoding='latin1'):
        w=L.split()
        if not w: continue
        c=w[0]
        if c=='joint': s=shlex.split(L);J.append([s[1],int(s[2]),None])
        elif c=='pq':
            v=[float(x) for x in w[1:]];v+= [1]*(10-len(v)) if len(v)<10 else []
            if an is None: pq.append(v)
            elif fr is not None: fr.append(v)
        elif c=='mesh': cur=[shlex.split(L)[1],'',[]];M.append(cur);base=len(vp)
        elif c=='material': cur[1]=shlex.split(L)[1] if len(w)>1 else ''
        elif c=='vp': vp.append([float(x) for x in w[1:4]])
        elif c=='vt': vt.append([float(x) for x in w[1:3]])
        elif c=='vn': vn.append([float(x) for x in w[1:4]])
        elif c=='vb': vb.append([float(x) for x in w[1:9]]+[0]*(9-len(w)))
        elif c=='fm': cur[2].append([int(x)+base for x in w[1:4]])
        elif c=='fa': cur[2].append([int(x) for x in w[1:4]])
        elif c=='animation': an=shlex.split(L)[1];A[an]=[]
        elif c=='frame': fr=[];A[an].append(fr)
    for j,v in zip(J,pq): j[2]=v
    vb=np.array(vb);F=next((A[k] for k in A if k.lower()==want),None) or next((A[k] for k in A if want in k.lower()),None) or list(A.values())[0]
    print(os.path.basename(f),list(A)[:60])
    return dict(pos=np.array(vp),uv=np.array(vt),nor=np.array(vn) if len(vn)==len(vp) else None,bi=vb[:,::2].astype(int),bw=vb[:,1::2],M=[(a,b,np.array(t)) for a,b,t in M],J=J,frame=lambda i:F[i])
def pose(m,fi):
    def glob(L):
        G=[]
        for (n,p,_),v in zip(m['J'],L):
            l=q2m(v[:3],v[3:7],v[7:10]);G.append(G[p]@l if p>=0 else l)
        return np.array(G)
    S=glob(m['frame'](fi))@np.linalg.inv(glob([j[2] for j in m['J']]))
    w=m['bw']/np.maximum(m['bw'].sum(1,keepdims=True),1e-9);B=np.einsum('vk,vkab->vab',w,S[m['bi']])
    P=np.einsum('vab,vb->va',B[:,:3,:3],m['pos'])+B[:,:3,3]
    if m['nor'] is not None: N=np.einsum('vab,vb->va',B[:,:3,:3],m['nor'])
    else:
        _,ix=np.unique(np.round(P,3),axis=0,return_inverse=True);ix=ix.ravel();N0=np.zeros((ix.max()+1,3))
        for _,_,t in m['M']:
            t=np.asarray(t);n=np.cross(P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]])
            for k in range(3): np.add.at(N0,ix[t[:,k]],n)
        N=-N0[ix]
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);return P,N
def jp(p,sz=1024):
    from PIL import Image
    i=np.array(Image.open(p).convert('RGB'))[:,:,::-1].copy()
    i=cv2.resize(i,(sz,sz),interpolation=cv2.INTER_AREA);return 'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',i,[1,90])[1]).decode()
def save(out,m,fi,tex,skip=()):
    P,N=pose(m,fi);r=lambda a:a[:,[1,2,0]]
    o=dict(pos=r(P).round(4).ravel().tolist(),nor=r(N).round(3).ravel().tolist(),uv=np.asarray(m['uv'],float).round(5).ravel().tolist(),parts=[])
    for n,mt,t in m['M']:
        T=tex(n,mt)
        print('  ',n,mt,len(t),T and T[0])
        if not T or not len(t): continue
        o['parts'].append(dict(ix=np.asarray(t).ravel().tolist(),map=jp(T[0]),norm=jp(T[1]) if T[1] else None,glow=jp(T[2]) if T[2] else None,spec=jp(T[3]) if T[3] else None))
    json.dump(o,open(out,'w'))
if __name__=='__main__':
    X='src2/xonotic_xonotic-data.pk3dir/';U='src2/UnvanquishedAssets_res-players_src.dpkdir/models/players/'
    ex=lambda p:p if os.path.exists(p) else None
    for n in 'erebus gak gakmasked ignis ignismasked megaerebus nyx pyria seraphina umbra'.split():
        f=X+f'models/player/{n}.iqm';m=iqm(f);sk=dict(l.strip().split(',')[:2] for l in open(f+'_0.skin') if ',' in l);L=[l.split() for l in open(f+'.framegroups')];i=int(next(l[0] for l in L if l[-1]=='idle'))
        def tex(a,b,sk=sk):
            t=sk.get(a,b);t=t.split('/')[-1];t=re.sub('fullbright$|fb$','',t);q=X+'textures/'+t
            return (q+'.tga',ex(q+'_norm.tga'),ex(q+'_glow.tga'),ex(q+'_gloss.tga')) if os.path.exists(q+'.tga') else ((q+'.jpg',ex(q+'_norm.jpg'),None,None) if os.path.exists(q+'.jpg') else None)
        print(n,i);save(f'c2/{n}.json',m,i,tex)
    for d,files in dict(level0=['level0'],level1=['level1'],level2=['level2'],level3=['level3'],level4=['level4'],builder=['builder'],human_bsuit=['human_bsuit'],human_male=['human_male']).items():
        m=iqe(U+d+f'/{d}.iqe','idle' if d not in('human_bsuit','human_male') else 'torso_stand')
        print(d,[(a,b) for a,b,_ in m['M']]);sk=[l.strip() for l in open(U+d+('/body_default.skin'))];print(sk)
