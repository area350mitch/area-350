import suit as z,json,numpy as np,base64 as b6
from w import *
u=lambda p:'data:image/jpeg;base64,'+b6.b64encode(open(p,'rb').read()).decode();L=[]
def put(M,f):
    Q=z.skin(M);NN=np.einsum('vk,vkab,vb->va',z.bw,M[z.bi][:,:,:3,:3],z.N);json.dump(dict(pos=Q.round(4).ravel().tolist(),nor=NN.round(3).ravel().tolist(),uv=z.uv.ravel().tolist(),parts=[dict(ix=z.ix[:,[0,2,1]].ravel().tolist(),map=u('suit-col.jpg'),norm=u('suit-nor.jpg'),glow=u('/tmp/gl.jpg'))]),open(f,'w'))
for c in('07_01','35_01','16_15'):
    O,_,_=z.recorded(c,.85,1.35,24)
    for k,a in((0,1.35),(4,1.35),(8,1.35),(12,1.35),(16,1.35),(20,1.35),(0,.1),(8,.1)): put(O[k],f'c2/q{c}{k}.json');L.append((f'c2/q{c}{k}.json',dict(a=a,g=0x35f2ff)))
put(z.RN[0][4],'c2/qr.json');L[-1]=('c2/qr.json',dict(a=.6,g=0x35f2ff))
sheet(shots(L),'/tmp/cw.png',8,290)
