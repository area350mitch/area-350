import subprocess,gzip,os
K=[1,2,3,4,7,8,9,10,11,12];out=b''
for f in (0,1):
    for k in K:
        c=(.013 if k!=3 else .018)*(1.8 if f else 1);n=(1500 if f else (9000 if k>6 else 8000))
        r=subprocess.run(['./cm',str(k),str(c),str(n)],capture_output=True);out+=r.stdout;out+=b'\0'*(-len(out)%4);print(r.stderr.decode().strip())
open('/home/claude/co3/crew.bin','wb').write(gzip.compress(out,9));print(os.path.getsize('/home/claude/co3/crew.bin'))
