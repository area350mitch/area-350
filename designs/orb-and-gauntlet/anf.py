import cv2,numpy as np,sys,subprocess
def frame(T,tm,W,SS,f='a.f32'):
    ox,oy,OR=map(float,subprocess.run(['./an',str(T),str(tm),str(W),str(SS),f],capture_output=True,text=True).stdout.split());tc=np.array([.8,.4,.95],np.float32)
    a=np.fromfile(f,np.float32).reshape(W,W,4);c=a[...,:3];al=a[...,3:];y,x=np.mgrid[0:W,0:W].astype(np.float32)/W;r2=(x-.5)**2+(y-.46)**2;k=np.exp(-r2*6);bg=np.dstack([.006+.016*k,.006+.016*k,.013+.045*k])
    d=np.hypot(x-ox,y-oy);fl=np.exp(-((T-.37)/.022)**2);g=np.exp(-d*(6-3*fl))*(.24+.85*fl);an=np.arctan2(y-oy,x-ox);g=g*(1+.13*np.sin(an*9+1+tm*.5)+.09*np.sin(an*23-tm*.8));c=c+(bg+g[...,None]*tc)*(1-al)+g[...,None]*tc*(.12+.5*fl)
    if T>.37:
        q=(T-.37)*3.2;w=np.exp(-((d-q)/.018)**2)*max(0,1-q/.9)*.7;c=c+w[...,None]*np.array([.6,.7,1.],np.float32)*(1-al*.5)
    b=np.maximum(c-.95,0).astype(np.float32);q=cv2.resize(b,(W//4,W//4),interpolation=3);c=c+sum(cv2.resize(cv2.GaussianBlur(q,(0,0),s*W/1000),(W,W))*g for s,g in((2,.32),(7,.22),(22,.16)));c=c*1.12;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);return (np.clip(c,0,1)[...,::-1]**(1/2.2)*255).astype(np.uint8)
if __name__=='__main__':
    I=[frame(T,T*4,300,1) for T in (.05,.25,.36,.45,.55,.68,.82,1.)];cv2.imwrite('t.jpg',np.vstack([np.hstack(I[:4]),np.hstack(I[4:])]))
