import numpy as np,cv2,sys
W,H=int(sys.argv[1]),int(sys.argv[2]);ks=range(int(sys.argv[3]),int(sys.argv[4])+1);I=[]
for k in ks:
    a=np.fromfile(f'c{k}.f32',np.float32).reshape(H,W,3)[:,:,::-1].copy();b=np.clip(a-.9,0,6);g=sum(cv2.GaussianBlur(b,(0,0),s*W/600)*w for s,w in((3,.4),(11,.30),(36,.25)))
    g=g+cv2.GaussianBlur(b,(0,0),sigmaX=W*.05,sigmaY=W*.002)*.35
    x=(a+g)*1.5;x=x*(1+x/9)/(1+x);x=x*(1-.4*np.hypot(*np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H)))[...,None]**2*.6);x=np.clip((np.clip(x,0,1)**(1/2.2)-.06)*1.12,0,1);I.append((x*255).astype(np.uint8));cv2.imwrite(f'c{k}.png',I[-1])
cv2.imwrite('sheet.jpg',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]))
