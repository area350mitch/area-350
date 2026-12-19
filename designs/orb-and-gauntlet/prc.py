import cv2,numpy as np,sys,subprocess
W=int(sys.argv[1]);SS=sys.argv[2];ks=[int(k) for k in sys.argv[3]];T={1:(1,.8,.7),2:(1,.35,.4),3:(1,.8,.7),4:(.7,.7,1),5:(.6,.8,1),6:(.45,.6,1)}
def one(k,orb):
    ox,oy=map(float,subprocess.run(['./cr',str(k),str(W),SS,f'p{k}.f32']+(['o'] if orb else []),capture_output=True,text=True).stdout.split())
    a=np.fromfile(f'p{k}.f32',np.float32).reshape(W,W,4);c=a[...,:3];al=a[...,3:];y,x=np.mgrid[0:W,0:W].astype(np.float32)/W;r=np.hypot(x-.5,y-.46);bg=np.dstack([.006+.016*np.exp(-r*r*7),.006+.016*np.exp(-r*r*7),.013+.045*np.exp(-r*r*6)])
    d=np.hypot(x-ox,y-oy);g=np.exp(-d*(5 if orb else 8))*(.30 if orb else .22);an=np.arctan2(y-oy,x-ox);g*=1+.13*np.sin(an*9+1)+.09*np.sin(an*23);c=c+(bg+g[...,None]*np.array(T[k]))*(1-al)+g[...,None]*np.array(T[k])*.12
    b=np.maximum(c-.95,0);q=cv2.resize(b,(W//4,W//4),interpolation=3);c=c+sum(cv2.resize(cv2.GaussianBlur(q,(0,0),s*W/1000),(W,W))*g for s,g in((2,.32),(7,.22),(22,.16)));c=c*1.12;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);return (np.clip(c,0,1)[...,::-1]**(1/2.2)*255).astype(np.uint8).copy()
R=[]
for k in ks:
    p=np.hstack([one(k,1),one(k,0)]);s=W/900
    for c,t in(((0,0,0),12),((255,255,255),4)):cv2.putText(p,'8'+'ABCDEF'[k-1],(int(34*s),int(100*s)),2,2.6*s,c,max(1,int(t*s)),16)
    cv2.rectangle(p,(0,0),(2*W-1,W-1),(70,60,50),2);R.append(p)
cv2.imwrite(sys.argv[4],np.vstack(R),[1,92])
