import numpy as np,cv2,sys
W,H=int(sys.argv[1]),int(sys.argv[2]);I=[]
for k in range(1,7):
    a=np.fromfile(f't{k}.f32',np.float32).reshape(H,W,3)[:,:,::-1].copy()
    b=np.clip(a-1.0,0,6);g=sum(cv2.GaussianBlur(b,(0,0),s*W/900)*w for s,w in((4,.35),(14,.25),(45,.22)))
    st=cv2.GaussianBlur(b,(0,0),sigmaX=W*.055,sigmaY=W*.0016)*.75+cv2.GaussianBlur(b,(0,0),sigmaX=W*.0016,sigmaY=W*.03)*.3
    x=(a+g+st)*1.3;x=x*(1+x/9)/(1+x);x=x*(1-.35*np.hypot(*np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,H)))[...,None]**2*.6);x=np.clip((np.clip(x,0,1)**(1/2.2)-.055)*1.12,0,1);I.append((x*255).astype(np.uint8));cv2.imwrite(f't{k}.png',I[-1])
cv2.imwrite('sheet.jpg',np.vstack([np.hstack(I[i:i+2]) for i in(0,2,4)]))
