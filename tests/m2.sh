W=$1;H=$2;M=$3;shift 3;timeout 112 python3 sc2.py $W $H $M "$@" 2>&1 | grep -v "Failed\|GL Dr\|accounts\|^If a\|^Allow\|^Use\|proxy" | cut -c1-600
python3 - $W $H $M "$@" <<'P'
import cv2,numpy as np,sys,os
W,H=int(sys.argv[1]),int(sys.argv[2]);k=5 if W<H else 3;w=1500//k;h=w*H//W
I=[cv2.resize(cv2.imread(f'/home/claude/cotest/s1_{sys.argv[3]}_{n}.png'),(w,h),interpolation=3) for n in sys.argv[4:] if os.path.exists(f'/home/claude/cotest/s1_{sys.argv[3]}_{n}.png')]
while len(I)%k:I.append(I[0]*0)
cv2.imwrite('/home/claude/cotest/s1m.jpg',np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]))
P
