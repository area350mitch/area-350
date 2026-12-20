import suit as z,json,numpy as np,base64 as b6
from w import *
u=lambda p:'data:image/jpeg;base64,'+b6.b64encode(open(p,'rb').read()).decode();L=[]
for t in(-90,-60,60,90):
    z.TW=t;M=z.idle(0);Q=z.skin(M);NN=np.einsum('vk,vkab,vb->va',z.bw,M[z.bi][:,:,:3,:3],z.N);json.dump(dict(pos=Q.round(4).ravel().tolist(),nor=NN.round(3).ravel().tolist(),uv=z.uv.ravel().tolist(),parts=[dict(ix=z.ix[:,[0,2,1]].ravel().tolist(),map=u('suit-col.jpg'),norm=u('suit-nor.jpg'),glow=u('/tmp/gl.jpg'))]),open(f'c2/t{t}.json','w'))
    for a in(.2,1.3): L.append((f'c2/t{t}.json',dict(a=a,head=.42,off=1.3,g=0x35f2ff)))
sheet(shots(L),'/tmp/tw.png',4)
