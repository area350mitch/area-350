rm -f s1_gov_*.png; timeout 116 python3 gov2.py 2>&1 | grep "^=\|^ERR\|Error:" | cut -c1-420 | head -20
python3 -c "
import cv2,numpy as np,os
n=['cr','1.5','4.9','7.4','10','c4','c9','c20','c40','h2.2','h6','h10'];I=[cv2.resize(cv2.imread(f's1_gov_{k}.png'),(270,540),interpolation=3) if os.path.exists(f's1_gov_{k}.png') else np.zeros((540,270,3),np.uint8) for k in n]
cv2.imwrite('s1m.jpg',np.vstack([np.hstack(I[:6]),np.hstack(I[6:])]))"
