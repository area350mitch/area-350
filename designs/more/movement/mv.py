import numpy as np
def bvh(code,d='/home/claude/mocap/b/'):
    L=open(f'{d}{code}.bvh').read().split('\n');J=[];st=[];ch=0;cur=None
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
        else: G.append(G[j['p']]@l);P.append(P[j['p']]+np.einsum('fab,b->fa',G[j['p']],j['o']))
    return [j['n'] for j in J],np.array(G).transpose(1,0,2,3),np.array(P).transpose(1,0,2),[j['p'] for j in J]
