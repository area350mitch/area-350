import cv2,numpy as np,sys,subprocess
W=int(sys.argv[1]);SS=sys.argv[2];out=[]
for k in range(5,11):
    ox,oy=map(float,subprocess.run(['./g',str(k),str(W),SS,f'o{k}.f32'],capture_output=True,text=True).stdout.split())
    a=np.fromfile(f'o{k}.f32',np.float32).reshape(W,W,4);c=a[...,:3];al=a[...,3:]
    y,x=np.mgrid[0:W,0:W].astype(np.float32)/W;r=np.hypot(x-.5,y-.46);bg=np.dstack([.008+.02*np.exp(-r*r*7),.009+.028*np.exp(-r*r*7),.02+.075*np.exp(-r*r*6)])
    d=np.hypot(x-ox,y-oy);c=c+bg*(1-al);glow=np.exp(-d*9)*.34+np.exp(-d*30)*.55;an=np.arctan2(y-oy,x-ox);glow*=1+.12*np.sin(an*9+1)+.08*np.sin(an*23);c=c+glow[...,None]*np.array([1.,.55,.18])
    b=np.maximum(c-1.0,0);q=cv2.resize(b,(W//4,W//4),interpolation=3);c=c+sum(cv2.resize(cv2.GaussianBlur(q,(0,0),s*W/1000),(W,W))*g for s,g in((2,.35),(7,.22),(22,.15)))
    c=c*1.15;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=np.clip(c,0,1)**(1/2.2);im=(c[...,::-1]*255).astype(np.uint8).copy();out.append(im)
    s=W/900;cv2.putText(im,str(k),(int(34*s),int(96*s)),cv2.FONT_HERSHEY_DUPLEX,2.6*s,(0,0,0),int(12*s),16);cv2.putText(im,str(k),(int(34*s),int(96*s)),cv2.FONT_HERSHEY_DUPLEX,2.6*s,(255,255,255),int(4*s),16)
cv2.imwrite('Gauntlets 5 to 10.jpg',np.vstack([np.hstack(out[i:i+2]) for i in (0,2,4)]),[1,92])
