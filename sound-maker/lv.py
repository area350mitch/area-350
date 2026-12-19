import numpy as np,subprocess,sys
for f in('crash','swat'):
    for af in('anull','highpass=f=300:p=2'):
        x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f+'.wav','-af',af,'-f','s16le','-'],capture_output=True).stdout,np.int16).reshape(-1,2)/32768;n=22050
        print(f,af[:5],' '.join('%02d'%(100*np.sqrt((x[i:i+n]**2).mean())) for i in range(0,len(x),n)))
