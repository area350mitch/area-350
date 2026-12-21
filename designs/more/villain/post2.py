import sys,numpy as np,cv2
f,W,H,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
a=np.fromfile(f,np.float32).reshape(H,W,3)
b=np.clip(a-.95,0,5); s=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA); g=sum(cv2.GaussianBlur(s,(0,0),k*W/1200)*w for k,w in((2,.35),(7,.25),(22,.22)))
a=a+cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC); a=np.maximum(a,0)*.74
a=(a*(2.51*a+.03))/(a*(2.43*a+.59)+.14); a=np.clip(a,0,1)**(1/2.2)

from PIL import Image,ImageDraw,ImageFont
H2,W2=a.shape[:2];yy,xx=np.mgrid[0:H2,0:W2];vg=1-.55*(((xx-W2/2)/(W2/2))**2+((yy-H2/2)/(H2/2))**2)*.6;a=np.clip(a*vg[...,None]+np.random.normal(0,.018,a.shape),0,1)
im=Image.fromarray((a*255).astype(np.uint8))
if len(sys.argv)>5:
    d=ImageDraw.Draw(im);F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
    d.text((40,30),'SHIP '+sys.argv[5],font=F(54),fill='white');d.text((42,96),sys.argv[6],font=F(28),fill=(150,235,255))
im.save(out,quality=93)
