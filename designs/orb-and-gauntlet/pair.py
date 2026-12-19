import cv2,numpy as np,sys,subprocess
W=int(sys.argv[1]);SS=sys.argv[2]
def one(k,orb):
    ox,oy=map(float,subprocess.run(['./g2',str(k),str(W),SS,'p.f32']+(['o'] if orb else []),capture_output=True,text=True).stdout.split())
    a=np.fromfile('p.f32',np.float32).reshape(W,W,4);c=a[...,:3];al=a[...,3:];y,x=np.mgrid[0:W,0:W].astype(np.float32)/W;r=np.hypot(x-.5,y-.46);bg=np.dstack([.008+.02*np.exp(-r*r*7),.009+.028*np.exp(-r*r*7),.02+.075*np.exp(-r*r*6)])
    d=np.hypot(x-ox,y-oy);c=c+bg*(1-al);g=np.exp(-d*(6 if orb else 9))*(.28 if orb else .34)+np.exp(-d*30)*(.25 if orb else .55);an=np.arctan2(y-oy,x-ox);g*=1+.12*np.sin(an*9+1)+.08*np.sin(an*23);c=c+g[...,None]*np.array([1.,.55,.18])*(1-al*.75 if orb else 1)
    b=np.maximum(c-1.0,0);q=cv2.resize(b,(W//4,W//4),interpolation=3);c=c+sum(cv2.resize(cv2.GaussianBlur(q,(0,0),s*W/1000),(W,W))*g for s,g in((2,.35),(7,.22),(22,.15)));c=c*1.15;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);return (np.clip(c,0,1)[...,::-1]**(1/2.2)*255).astype(np.uint8).copy()
R=[]
for k in range(5,11):
    p=np.hstack([one(k,1),one(k,0)]);s=W/900
    for c,t in(((0,0,0),12),((255,255,255),4)):cv2.putText(p,str(k),(int(34*s),int(96*s)),2,2.6*s,c,max(1,int(t*s)),16)
    cv2.rectangle(p,(0,0),(2*W-1,W-1),(70,60,50),2);R.append(p)
cv2.imwrite('Orbs and gauntlets 5 to 10.jpg',np.vstack(R),[1,91])
