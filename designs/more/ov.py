
import numpy as np,cv2,sys
W,H,n=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
q=np.fromfile('ov.f32',np.float32).reshape(H,W,4);a=q[:,:,[2,1,0]].copy();al=q[:,:,3:];S=max(W,H)
b=np.clip(a-.9,0,6);g=sum(cv2.GaussianBlur(b,(0,0),s*S/900)*w for s,w in((3,.4),(11,.28),(36,.20)))
tm=lambda x:np.clip((np.clip(x*1.5*(1+x*1.5/9)/(1+x*1.5),0,1)**(1/2.2)-.05)*1.10,0,1)
c=tm(a+g);A=np.clip(al+(1-al)*c.max(2,keepdims=True),0,1);rgb=np.where(A>1e-3,c/np.maximum(A,1e-3),0)
im=(np.dstack([np.clip(rgb,0,1),A])*255).astype(np.uint8);cv2.imwrite(n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,86]);bg=np.full((H,W,3),(90,40,70),np.uint8);cv2.imwrite(n+'.jpg',(bg*(1-A)+c*255).clip(0,255).astype(np.uint8))
