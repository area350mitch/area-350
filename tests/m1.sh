W=$1;H=$2;shift 2;timeout 112 python3 sc1.py $W $H "$@" 2>&1 | grep "^[a-z]*:\|ERR\|Error"
python3 - $W $H "$@" <<'P'
import cv2,numpy as np,sys
W,H=int(sys.argv[1]),int(sys.argv[2]);k=5 if W<H else 3;w=1500//k;h=w*H//W
I=[cv2.resize(cv2.imread('s1_'+n.replace(':','_')+'.png'),(w,h),interpolation=3) for n in sys.argv[3:]]
while len(I)%k:I.append(I[0]*0)
cv2.imwrite('s1m.jpg',np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]))
P
