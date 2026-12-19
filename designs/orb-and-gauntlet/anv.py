import numpy as np,cv2,subprocess,wave
from anf import frame
FP=20;seg=[(1.0,.02,.12),(3.5,.12,1),(1.4,1,1),(3.0,1,.12),(.9,.12,.04)];Ts=[]
for d,a,b in seg:
    n=int(d*FP);Ts+=[a+(b-a)*i/n for i in range(n)]
# sound
sr=44100;N=int(sr*len(Ts)/FP);t=np.arange(N)/sr;rng=np.random.default_rng(3);o=np.zeros(N);T=np.interp(t*FP,np.arange(len(Ts)),Ts)
o+=.10*np.sin(2*np.pi*55*t+.6*np.sin(2*np.pi*.7*t))+.05*np.sin(2*np.pi*110.5*t);ph=np.cumsum(110+330*np.clip((T-.1)/.9,0,1))/sr;o+=.05*np.sin(2*np.pi*ph)*np.clip((T-.1)/.3,0,1)
def add(at,s):
    i=int(at*sr);e=min(N,i+len(s))
    if i<N:o[i:e]+=s[:e-i]
tt=np.arange(int(sr*1.2))/sr
for up in(1,0):
    j=next(i for i in range(len(Ts)) if (Ts[i]>.365 if up else i>FP*5 and Ts[i]<.38))/FP
    k=(np.sin(2*np.pi*(48*tt+14*(1-np.exp(-tt*18))))*np.exp(-tt*5)*.8+rng.normal(0,1,len(tt))*np.exp(-tt*14)*.14);add(j,k)
sc=[659,784,988,1175,1319,1568,1976,2349]
for c in range(64):
    tr=.40+.5*c/64;i0=next(i for i in range(len(Ts)) if Ts[i]>=tr);i1=next(i for i in range(int(FP*5.9),len(Ts)) if Ts[i]<=tr)
    for at,g in((i0/FP,1),(i1/FP,.8)):
        f=sc[(c*5)%8]*(1+c//32*.5);e=tt[:int(sr*.5)];add(at+rng.random()*.05,g*.045*np.sin(2*np.pi*f*e)*np.exp(-e*11)+g*.02*np.sin(2*np.pi*f*2.76*e)*np.exp(-e*18))
o=np.tanh(o*1.3)*.8;f=min(1,1);o*=np.clip(t*3,0,1)*np.clip((t[-1]-t)*3,0,1);w=wave.open('a.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((o*32000).astype(np.int16).tobytes());w.close()
ff=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 640x640 -r 20 -i - -i a.wav -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 128k -shortest -movflags +faststart tmp.mp4'.split(),stdin=subprocess.PIPE)
for i,T in enumerate(Ts):
    ff.stdin.write(cv2.resize(frame(T,i/FP,920,1),(640,640),interpolation=3).tobytes())
    if i%20==0:print(i,len(Ts),flush=True)
ff.stdin.close();ff.wait();subprocess.run(['mv','tmp.mp4','Orb to gauntlet and back.mp4']);print('DONE')
