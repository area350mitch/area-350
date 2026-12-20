import sys;sys.path.insert(0,'.')
from w import *
from PIL import Image as I,ImageDraw as D,ImageFont as F
import glob
c=lambda n,**o:(f'c2/{n}.json',o)
T='three.js/examples/models/gltf/Soldier.glb';H='glTF-Sample-Assets/Models/SciFiHelmet/glTF/SciFiHelmet.gltf'
A=[('Horned alien',c('gak',a=-.1,g=0x39ff9a),dict(head=.22)),('Masked alien',c('gakmasked',a=-.1,g=0x39ff9a),dict(head=.22)),('Smiling beast',c('level3',a=.3),dict(head=.5,off=.72,cz=.1)),('Armored bug king',c('level4',a=.1),dict(head=.4,off=.5,cz=.2)),('Mantis',c('level1',a=.3),dict(head=.5,off=.4,cz=.4)),('Green swamp thing',c('builder',a=.4),dict(head=.75,off=.7,cz=.2))]
B=[('Heavy armor',c('human_bsuit',a=.1),dict(head=.22)),('Gold armor',c('human_male',a=.1),dict(head=.2)),('Desert soldier',(T,dict(an='Idle',a=3.35)),dict(head=.24)),('War mask',(H,dict(a=.4)),dict(head=.85)),('Blue light suit',c('erebus',a=-.1,g=0x35f2ff),dict(head=.2)),('Dark visitor',c('umbra',a=-.1,g=0x9a5bff),dict(head=.22))]
hf=glob.glob('/root/.fonts/*ichroma*')[0];bf=(glob.glob('/root/.fonts/*hakra*Semi*')+glob.glob('/root/.fonts/*hakra*'))[0]
L=A+B;S=[]
for n,(u,o),h in L: S+=[(u,o),(u,{**o,**h})]
fs=shots(S)
def page(X,k,title,sub,out):
    W,CW,CH=1200,580,700;im=I.new('RGB',(W,170+3*(CH+20)),(8,8,22));d=D.Draw(im);d.text((24,26),title,font=F.truetype(hf,42),fill=(234,240,255));d.text((24,96),sub,font=F.truetype(bf,32),fill=(143,239,255))
    for i,(n,_,_) in enumerate(X):
        x=14+(i%2)*(CW+12);y=160+(i//2)*(CH+20);b=I.open(fs[2*(k+i)]);h=I.open(fs[2*(k+i)+1])
        d.rectangle([x,y,x+CW,y+CH],fill=(11,11,28))
        im.paste(b.resize((430,562)).crop((20,0,410,562)),(x+4,y+70));z=h.resize((230,301)).crop((0,36,230,266));m=I.new('L',(230,230),0);D.Draw(m).polygon([(46,0),(190,0),(230,36),(230,170),(170,230),(0,230),(0,46)],fill=255);im.paste(z,(x+CW-238,y+90),m)
        q=x+CW-238;p=[(q+46,y+90),(q+190,y+90),(q+230,y+126),(q+230,y+260),(q+170,y+320),(q,y+320),(q,y+136),(q+46,y+90)];d.line(p,fill=(53,242,255),width=4)
        d.rectangle([x,y,x+64,y+60],fill=(182,255,92));d.text((x+32,y+30),str(11+k+i),font=F.truetype(hf,30),fill=(10,20,8),anchor='mm');d.text((x+80,y+30),n,font=F.truetype(bf,36),fill=(255,255,255),anchor='lm')
    im.save(out)
page(A,0,'MORE LIKE THE ALIEN','Small picture = how he looks in the talk bubble','/home/claude/dz/More like the alien.png')
page(B,6,'MORE LIKE YOUR ROBOT','Small picture = how he looks in the talk bubble','/home/claude/dz/More like your robot.png')
