import sys,numpy as np,cv2
from mv import bvh
rows=[]
for c in sys.argv[2:]:
    N,G,P,par=bvh(c);F=len(P);P=P[1:];F-=1;im=np.full((150,1400,3),24,np.uint8);n=14
    for k in range(n):
        f=int(k*(F-1)/(n-1));p=P[f]-P[f][0]*[1,0,1];h=P[0][0];a=0.7
        x=p[:,0]*np.cos(a)+p[:,2]*np.sin(a);y=p[:,1]
        for i,q in enumerate(par):
            if q>=0: cv2.line(im,(int(50+k*100+x[i]*3.3),int(140-y[i]*3.5)),(int(50+k*100+x[q]*3.3),int(140-y[q]*3.5)),(80,200,255) if 'Left' in N[i] else (255,160,80) if 'Right' in N[i] else (230,230,230),2,cv2.LINE_AA)
        cv2.putText(im,str(f),(k*100+5,148),0,.35,(150,150,150),1)
    d=np.linalg.norm(P[-1,0,[0,2]]-P[0,0,[0,2]])
    cv2.putText(im,f'{c} {F/120:.1f}s d{d:.0f}',(4,12),0,.42,(255,255,255),1);rows.append(im)
cv2.imwrite(sys.argv[1],np.vstack(rows))
