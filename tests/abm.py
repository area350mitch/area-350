import cv2,numpy as np,glob,sys
N=sorted(f.split('new_')[1] for f in glob.glob('/home/claude/mk/ab/new_*.png'))
def rd(k,n):
    im=cv2.imread(f'/home/claude/mk/ab/{k}_{n}');im=im[int(im.shape[0]*.09):int(im.shape[0]*.91)] if im is not None else np.zeros((996,624,3),np.uint8);return cv2.resize(im,(235,375),interpolation=3)
rows=[]
for i in range(0,len(N),8):
    q=N[i:i+8]
    for k in('old','new'):
        r=[rd(k,n) for n in q]
        while len(r)<8:r.append(r[0]*0)
        rows.append(np.hstack(r))
cv2.imwrite('ab.jpg',np.vstack(rows))
