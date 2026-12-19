import numpy as np,subprocess,sys
C,cut,out=sys.argv[1],[float(x) for x in sys.argv[2].split(',')],sys.argv[3];SR=44100
def rd(p):return np.fromfile(p,np.int16).reshape(-1,2)/32768
def wav(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','s16le','-ar','44100','-ac','2','-'],capture_output=True).stdout,np.int16).reshape(-1,2)/32768
def dur(f):return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def fit(x,d):n=int(d*SR);return np.vstack([x,np.zeros((max(0,n-len(x)),2))])[:n]
a=fit(rd('newA.pcm'),dur('newA.mp4'))*2.2
b=fit(rd('newB.pcm'),dur('newB.mp4'));n=int(33.7*SR);b[:n]*=0;w=wav('../snd/crash.wav')[:n];b[:len(w)]+=w
c=fit(rd(C+'.pcm'),dur(C+'.mp4'));n=int(22.8*SR);c[:n]*=0;w=wav('../snd/swat.wav')[:n];c[:len(w)]+=w;c[n:int(51*SR)]*=2.2
if len(cut)==2:c=np.vstack([c[:int(cut[0]*SR)],c[int(cut[1]*SR):]]);vc=f"[2:v]select='lt(t,{cut[0]})+gte(t,{cut[1]})',setpts=N/20/TB[c]"
else:vc="[2:v]null[c]"
x=np.tanh(np.vstack([a,b,c]));(x*32000).astype(np.int16).tofile('/tmp/j.raw')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','newA.mp4','-i','newB.mp4','-i',C+'.mp4','-f','s16le','-ar','44100','-ac','2','-i','/tmp/j.raw','-filter_complex',vc+';[0:v][1:v][c]concat=n=3:v=1,format=yuv420p[v]','-map','[v]','-map','3:a','-c:v','libx264','-crf','25','-preset','veryfast','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',out],check=True);print(dur(out))
