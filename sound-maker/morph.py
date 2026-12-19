# big movie sound for the orb going in and the arm coming out
import numpy as np,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve,sosfiltfilt
SR=44100;R=np.random.default_rng(350)
def T(d):return np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2):
    return sosfilt(butter(o,[lo/(SR/2),min(hi,SR*.49)/(SR/2)],'band',output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f/(SR/2),'low',output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f/(SR/2),'high',output='sos'),x)
def nz(d):return R.standard_normal(int(d*SR))
def sat(x,g):return np.tanh(x*g)/np.tanh(g)
def env(t,a,d):return np.minimum(t/a,1)*np.exp(-np.maximum(t-a,0)/d)
def sweeplp(x,f):   # moving lowpass, f per sample, two poles, done in blocks
    B=512;out=np.zeros_like(x);zi=None
    for i in range(0,len(x),B):
        s=butter(2,min(max(f[i],30),SR*.45)/(SR/2),'low',output='sos')
        if zi is None:zi=np.zeros((1,2))
        out[i:i+B],zi=sosfilt(s,x[i:i+B],zi=zi)
    return out
def phase(f):return 2*np.pi*np.cumsum(f)/SR
def saw(f,ph=0):p=(np.cumsum(f)/SR+ph)%1;return 2*p-1
class Mix:
    def __init__(s,d):s.n=int(d*SR);s.dry=np.zeros((s.n,2));s.wet=np.zeros((s.n,2))
    def add(s,x,t,v=1,pan=0,wet=.25):
        i=int(t*SR);x=x[:max(0,s.n-i)];
        if x.ndim==1:
            a=(pan+1)*np.pi/4;x=np.stack([x*np.cos(a),x*np.sin(a)],1)*1.2
        s.dry[i:i+len(x)]+=x*v;s.wet[i:i+len(x)]+=x*v*wet
    def out(s,name,dk=2.6):
        t=T(3.6);ir=[]
        for c in range(2):
            n=nz(3.6);ir.append(lp(n,900)*np.exp(-t/ (dk*.36))*1.6+bp(n,900,4000)*np.exp(-t/(dk*.2))+hp(n,4000)*np.exp(-t/(dk*.09))*.5)
        ir=np.stack(ir,1);ir[:int(.018*SR)]*=.1;ir/=np.sqrt((ir**2).sum(0))
        w=np.stack([fftconvolve(s.wet[:,c],ir[:,c])[:s.n] for c in range(2)],1)
        y=(s.dry+hp(w.T,90).T*.45).T
        y=hp(y,32);y=y-.72*lp(y,85,1)+1.1*bp(y,350,3800,1)+.4*hp(y,5000,1)   # a phone speaker has no deep bass: carry the weight in the middle
        y=y.T;y=y/np.percentile(np.abs(y),99.5);y=np.tanh(y*1.1);y/=np.abs(y).max()/.97
        f=int(.35*SR);y[-f:]*=np.linspace(1,0,f)[:,None]
        (y*32767).astype(np.int16).tofile('/tmp/s.raw');subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','/tmp/s.raw','-b:a','160k',name+'.mp3']);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','/tmp/s.raw',name+'.wav'])
# ---- the pieces
def impact(d=3,f0=150,f1=27,g=3.2):      # the hit you feel in your chest
    t=T(d);f=f1+(f0-f1)*np.exp(-t/.055);k=np.sin(phase(f))*np.exp(-t/(d*.22));k=sat(k,g)
    c=bp(nz(d),60,900)*np.exp(-t/.10)*1.5+bp(nz(d),1200,7000)*np.exp(-t/.028)*1.1
    r=lp(nz(d),120,3)*np.exp(-t/(d*.3))*3.2
    g2=bp(sat(k*4,4),140,900)*1.1;return sat(k*.85+g2+c*.9+r*.4,2.0)
def metal(d=2.5,b=92):                     # a struck hull, not a bell: many uneven partials, dirty
    t=T(d);x=0
    for i in range(26):
        f=b*(1+i*.73+R.random()*.6)**1.18;x=x+np.sin(2*np.pi*f*t+R.random()*6)*np.exp(-t/(d*.5/(1+i*.22)))*(1/(1+i*.28))
    return sat(x*.35*(1+.3*lp(nz(d),40)*6),2.2)
def braam(d,f=36.7,bite=1.):               # low brass, detuned, opens up then closes
    t=T(d);x=0
    for m,v in((1,1),(1.004,.9),(.996,.9),(2,.7),(2.007,.6),(1.498,.45),(3.01,.3),(4,.25)):x=x+v*saw(np.full(len(t),f*m)*(1-.012*np.exp(-t/.08)),R.random())
    x=sweeplp(sat(x*.45,2.6),120+2600*bite*np.minimum(t/.05,1)*np.exp(-t/(d*.28)))
    return sat(x*np.minimum(t/.02,1)*np.exp(-t/(d*.42)),1.9)
def riser(d,p=2.2):
    t=T(d);u=t/d;n=sweeplp(nz(d),200+9000*u**3);n=hp(n,120)
    f=55*2**(u**1.6*2.6);x=sum(saw(f*m,R.random()) for m in(1,1.008,.993,1.5,2.01))*.22;x=sweeplp(sat(x,2),200+5200*u**2.5)
    trem=.55+.45*np.sin(phase(4+22*u**2));return (n*.55+x*1.1*trem)*u**p
def suck(d):t=T(d);u=t/d;return hp(sweeplp(nz(d),300+11000*u**2),250)*u**4
def zapp(d,dens=45):                       # electricity: rough buzz plus hard random snaps
    t=T(d);gate=np.repeat(R.random(int(d*38)+2)**1.6,SR//38+1)[:len(t)];gate=lp(gate,90,1)
    b=saw(np.full(len(t),61.)*(1+.04*lp(nz(d),9)*30))*(saw(np.full(len(t),121.3))>0.2);b=bp(sat(b*3+nz(d)*.5,3),700,6500)
    s=np.zeros(len(t));k=R.integers(0,len(t),int(d*dens));s[k]=R.random(len(k))**2*np.sign(R.random(len(k))-.5);h=T(.012);s=fftconvolve(s,bp(nz(.012),1500,12000)*np.exp(-h/.0022))[:len(t)]
    return b*gate*.5+s*.9
def crack(big=0.):                         # ice breaking under weight
    d=.35+big*.5;t=T(d);x=bp(nz(d),900,13000)*np.exp(-t/(.006+.02*big))*1.4
    for _ in range(int(2+big*5)):
        o=int(R.random()*.05*SR);q=T(.10+.1*big);f=350+R.random()*300+(7500*R.random()+2500)*np.exp(-q/.008);c=np.sin(phase(f))*np.exp(-q/(.018+.03*big));x[o:o+len(c)]+=c[:len(x)-o]*.5
    for _ in range(5):f=1800+R.random()*6500;x+=np.sin(2*np.pi*f*t+R.random()*6)*np.exp(-t/(.03+R.random()*.10))*.10
    return x+lp(nz(d),220)*np.exp(-t/.05)*big*4
def growl(d,f0,f1):                        # something alive, low, getting bigger
    t=T(d);u=t/d;f=f0*(f1/f0)**u*(1+.05*lp(nz(d),14)*25);x=sat(sum(saw(f*m,R.random()) for m in(1,1.013,.5)),3)
    a=bp(x,260,720)+.8*bp(x,1000,1700);return sat((lp(x,170)*.9+a*.9)*(.6+.4*np.sin(phase(23+14*u))),2)
def hum(d,f=55,w=.5):
    t=T(d);x=sum(np.sin(2*np.pi*f*m*t+R.random()*6)*v for m,v in((1,1),(1.006,.9),(2.01,.5),(3.0,.28),(4.03,.2),(5.02,.1)));return sat(x*.45,2)*(1-w+w*np.sin(2*np.pi*3.2*t))
def whoosh(d,f=700):t=T(d);u=t/d;e=np.sin(np.pi*u**.7)**2;return bp(nz(d),120,5000)*e*.5+sweeplp(nz(d),200+f*6*e)*e*.8
def rocks(d,n):
    x=np.zeros(int(d*SR))
    for _ in range(n):
        o=int((R.random()**1.8)*(d-.2)*SR);q=T(.13);f=110+R.random()*700;x[o:o+len(q)]+=(bp(nz(.13),f,f*4)*np.exp(-q/(.010+.02*R.random())))*(.3+R.random())*1.3*np.exp(-o/SR/d*1.5)
    return x
def stereo(f,*a):return np.stack([f(*a),f(*a)],1)

def forward():
    H,A,D,F,L=3.0,5.3,8.5,9.1,9.55;m=Mix(15)
    # it wakes up
    t=T(H);m.add(hum(H,41,.35)*(t/H)**1.1,0,.2,0,.2);m.add(stereo(riser,2.86),0,.75,0,.3);m.add(growl(2.5,38,64)*(T(2.5)/2.5)**1.5,.35,.26,0,.35)
    z=stereo(zapp,2.3,30)*((T(2.3)/2.3)**1.4)[:,None];m.add(z,.55,.55,0,.25)
    for i,x in enumerate((.7,1.35,1.85,2.2,2.45)):m.add(impact(.8,90,34,2)*.7,x,.35+.09*i,0,.3)   # heartbeat, faster
    m.add(stereo(suck,.5),2.36,1.0,0,.1)
    for c in(m.dry,m.wet):c[int(2.875*SR):int(H*SR)]*=np.linspace(1,0,int(H*SR)-int(2.875*SR))[:,None]**3   # a breath of nothing
    # HIT
    m.add(impact(4,190,25,4),H,1.5,0,.35);m.add(metal(2.4,71),H,.55,.1,.6);m.add(braam(3.2,32.7,1.2),H+.01,1.15,0,.4);m.add(stereo(whoosh,1.1,1200),H,.7,0,.5);m.add(crack(1),H+.01,.8,-.3,.5)
    m.add(rocks(1.8,60),H+.25,.5,.3,.3);t=T(A-H+.4);m.add(stereo(zapp,A-H+.4,70)*np.exp(-t/.7)[:,None],H+.12,.6,0,.3);m.add(hum(5.6,49,.55)*np.minimum(T(5.6)/.4,1),H+.1,.14,0,.1);m.add(growl(2.3,70,44)*np.exp(-T(2.3)/.8),H+.3,.34,0,.5)
    # it runs down his arm and the crystals tear out, faster and faster
    m.add(stereo(riser,D-A+.05,2.6),A-.4,.42,0,.3);m.add(growl(3.1,46,92)*(T(3.1)/3.1)**1.4,A,.26,0,.3);m.add(stereo(zapp,3.2,80),A-.2,.20,0,.2)
    for i in range(120):
        u=(i/120)**.8;x=A+u*(D-.35-A)+R.random()*.03;m.add(crack(R.random()**3*.6),x,.22+.30*u*R.random(),R.random()*1.4-.7,.35)
    for i in range(1,10):
        x=A+(i/9)**(1/.85)*(D-.35-A);m.add(crack(1.),x,.75,(-1)**i*.35,.4);m.add(impact(1.1,120,36,3),x,.50+.05*i,0,.3);m.add(metal(.9,110+i*9)*.6,x,.18+.02*i,0,.5)
    m.add(stereo(suck,.34),D-.36,.8,0,.1)
    # the last piece locks in
    m.add(impact(3,210,28,4),D,1.25,0,.4);m.add(braam(2.2,43.65,1.4),D,.95,0,.4);m.add(crack(1),D,1.1,0,.6);m.add(metal(2.2,83),D,.5,0,.6);m.add(stereo(zapp,.8,120)*np.exp(-T(.8)/.25)[:,None],D,.8,0,.3)
    # he falls and punches the ground
    m.add(stereo(whoosh,.6,900),F-.1,.9,0,.1);m.add(impact(4.5,230,22,5),L,1.8,0,.35);m.add(metal(2.8,58),L,.6,0,.6);m.add(braam(4,27.5,1.0),L+.01,1.25,0,.45);m.add(crack(1),L,1.2,.2,.5);m.add(crack(1),L+.06,.8,-.4,.5);m.add(stereo(rocks,2.6,90),L+.12,.75,0,.3)
    t=T(3.5);m.add(stereo(lambda:lp(nz(3.5),95,3))*(np.exp(-t/1.3)*3)[:,None],L,.8,0,.2)
    for i in range(14):m.add(crack(R.random()*.25),L+.8+i*.16+R.random()*.1,.16*(1-i/16),R.random()-.5,.6)
    t=T(4.6);m.add(hum(4.6,49,.4)*np.minimum(t/1.2,1)*np.minimum((4.6-t)/1.5,1),10.2,.10,0,.2);m.add(stereo(zapp,3.6,9)*.5,11,.35,0,.4)
    m.out('morph')
def backward():
    G,HO,O=.9,3.0,3.9;m=Mix(8.4);t=T(HO)
    m.add(hum(O,49,.5)*np.minimum(T(O)/.5,1),0,.14,0,.1);m.add(stereo(riser,O-.12-G,2.4),G,.7,0,.3);m.add(growl(O-G,88,40)*(T(O-G)/3)[:,]**1.3,G,.28,0,.3);m.add(stereo(zapp,O-G-.1,60),G,.28,0,.2)
    for i in range(80):u=(i/80)**.9;m.add(crack(R.random()**3*.5)[::-1]*.9 if i%3==0 else crack(R.random()**3*.5),G+u*(HO-G)+R.random()*.03,.18+.3*(1-u)*R.random(),R.random()*1.2-.6,.35)
    for i in range(7):m.add(impact(.9,110,34,3),G+i*.3,.4+.05*i,0,.25);m.add(crack(.9),G+i*.3,.6,(-1)**i*.3,.35)
    m.add(stereo(suck,.6),O-.66,1.1,0,.1)
    for c in(m.dry,m.wet):c[int((O-.1)*SR):int(O*SR)]*=np.linspace(1,0,int(O*SR)-int((O-.1)*SR))[:,None]**3
    m.add(impact(4,210,25,5),O,1.7,0,.35);m.add(braam(3.2,32.7,1.3),O+.01,1.2,0,.4);m.add(metal(2.5,66),O,.5,0,.6);m.add(stereo(whoosh,1.2,1400),O,.9,0,.4);m.add(rocks(1.6,50),O+.2,.45,.2,.3);m.add(stereo(zapp,1.6,70)*np.exp(-T(1.6)/.5)[:,None],O+.05,.7,0,.3)
    for i,x in enumerate((O+.5,O+.95,O+1.35)):m.add(stereo(whoosh,.5,500),x,.45,(-1)**i*.6,.2)
    m.add(impact(1.2,100,38,2),O+2.0,.6,0,.3);m.add(hum(2.6,55,.4)*np.minimum(T(2.6)/.6,1),O+1.6,.10,0,.2);m.out('morph2')
def wheel():   # film seconds after his hand lands: portal 4.45 later, truck launches 5.65, gone 9.35, portal shuts 9.7
    P,GO,IN,SH=4.45,5.65,9.35,9.72;m=Mix(12.5)
    m.add(impact(2.6,170,32,4),0,1.2,0,.3);m.add(crack(1),0,.8,0,.5);m.add(metal(1.8,78),0,.5,0,.5);m.add(stereo(zapp,P,60)*np.exp(-T(P)/1.6)[:,None],.02,.5,0,.2)
    m.add(stereo(riser,P-.12,2.0),0,.75,0,.3);t=T(P);m.add(sat(hum(P,55,.6)*2+.5*bp(saw(np.linspace(55,110,len(t))),200,1400),2)*(t/P)**1.2,0,.30,0,.3)
    for i in range(9):m.add(crack(.5+R.random()*.5),1.7+i*.26,.35+.03*i,(-1)**i*.5,.4);m.add(impact(.7,100,40,3),1.7+i*.26,.28+.04*i,0,.2)
    m.add(stereo(suck,.5),P-.56,1.,0,.1)
    for c in(m.dry,m.wet):c[int((P-.1)*SR):int(P*SR)]*=np.linspace(1,0,int(P*SR)-int((P-.1)*SR))[:,None]**3
    m.add(impact(4.2,220,24,5),P,1.7,0,.4);m.add(braam(4,32.7,1.3),P+.01,1.2,0,.45);m.add(metal(2.6,60),P,.5,0,.6);m.add(stereo(rocks,2.2,80),P+.1,.6,0,.3)
    d=SH-P;t=T(d);sw=sweeplp(nz(d),500+350*np.sin(phase(np.full(len(t),1.7))))*(.6+.4*np.sin(phase(np.full(len(t),1.7))));m.add(np.stack([sw,np.roll(sw,900)],1)*np.minimum(t/.6,1)[:,None],P,.42,0,.3);m.add(growl(d,44,58),P+.2,.16,0,.4)
    # his diesel, flat out
    d=IN-GO;t=T(d);f=19+19*(t/d)**.7;e=sat(sum(saw(f*k,R.random())*v for k,v in((1,1),(2,.8),(4,.6),(8,.35)))*.6+bp(nz(d),300,1500)*(saw(f*4)>.3)*.8,2.5);m.add(bp(e,70,2400)*np.minimum(t/.3,1),GO,.75,0,.15);m.add(stereo(riser,d,1.8),GO,.45,0,.3)
    m.add(stereo(whoosh,1.0,1500),IN-.35,1.1,0,.4);m.add(impact(2.6,160,28,4),IN,1.0,0,.5);m.add(stereo(suck,.4),SH-.42,.9,0,.1);m.add(impact(2.4,130,26,5),SH,1.3,0,.6);m.add(crack(1),SH,.8,0,.6)
    m.out('wheel')
def tink(v=1):     # the orb hitting the ground: hard, glassy, with weight under it
    t=T(.9);x=sum(np.sin(2*np.pi*f*t+R.random()*6)*np.exp(-t/d)*a for f,d,a in((412,.10,.9),(987,.22,.6),(1630,.30,.45),(2710,.20,.35),(4420,.12,.25),(6100,.06,.2)));return x*.35*v+impact(.9,130,50,2)*.4*v+crack(.2)[:1]*0
def fire(d):
    t=T(d);s_=np.zeros(len(t));k=R.integers(0,len(t),int(d*26));s_[k]=R.random(len(k))**3;h=T(.02);return bp(nz(d),90,700)*(.6+.4*lp(nz(d),5)*25)*.35+fftconvolve(s_,bp(nz(.02),900,8000)*np.exp(-h/.004))[:len(t)]*1.6
def engine(d,f0,f1):  # big diesel
    t=T(d);f=np.linspace(f0,f1,len(t));e=sat(sum(saw(f*k,R.random())*v for k,v in((1,1),(2,.8),(4,.5),(6,.3)))*.6+bp(nz(d),300,1600)*(saw(f*4)>.25)*.9,2.4);return bp(e,70,2600)
def wail(d,lo=620,hi=1250,r=.28,ph=0):
    t=T(d);f=lo+(hi-lo)*(.5-.5*np.cos(phase(np.full(len(t),r))+ph));return bp(sat(saw(f)*1.4,2),500,3600)*.5
def rotor(d,r=11.5):
    t=T(d);p=(t*r)%1;b=np.exp(-p*9);return sat(lp(nz(d),260)*b*6+bp(nz(d),300,1800)*b*.7,2)
def squelch(d):     # radio: hiss, a click, and a voice too broken up to make out
    t=T(d);n=bp(nz(d),700,3200)*.22;f=118*(1+.12*lp(nz(d),3)*60);v=saw(f);a=np.repeat(R.random(int(d*9)+2)>.28,SR//9+1)[:len(t)];c=[480+300*R.random(),1500+700*R.random()]
    for q in np.array_split(np.arange(len(t)),max(1,int(d*6))):
        c=[350+500*R.random(),1000+1300*R.random()];z=v[q[0]:q[-1]+1];v[q[0]:q[-1]+1]=bp(z,c[0]*.8,c[0]*1.25)*1.4+bp(z,c[1]*.85,c[1]*1.15)
    v=bp(sat(v*3,3),450,2900)*lp(a.astype(float),30);x=n+v*.5;x[:int(.02*SR)]+=nz(.02)*.8;x[-int(.09*SR):]+=bp(nz(1)[:int(.09*SR)],900,4000)*1.2;return x
def ramp(x,a,b):n=len(x);t=np.arange(n)/SR;e=np.minimum(t/a,1)*np.minimum((n/SR-t)/b,1);return x*(e[:,None] if x.ndim>1 else e)
def doppler(x,c,w):  # comes, passes at c seconds, goes: louder and brighter at the pass, dropping in pitch after
    t=np.arange(len(x))/SR;g=1/(1+((t-c)/w)**2);k=1+.06*np.tanh(-(t-c)/w);i=np.cumsum(k);i=i/i[-1]*(len(x)-1);y=np.interp(i,np.arange(len(x)),x);pan=np.tanh((t-c)/w*.9);return np.stack([y*np.sqrt((1-pan)/2+.08),y*np.sqrt((1+pan)/2+.08)],1)*g[:,None]
def crash():
    H,G=4.4,13.2;m=Mix(33.7);t=T(H)
    m.add(stereo(lambda:sweeplp(nz(H),250+4200*(t/H)**2.2)),0,0,0,0);w=stereo(lambda:sweeplp(nz(H),250+4500*(t/H)**2)*(.25+.75*(t/H)**1.6));m.add(w,0,.75,0,.1);f=900*(120/900)**((t/H)**1.4)
    m.add(bp(sat(np.sin(phase(f))+.5*saw(f*.5),2),90,2600)*(.2+.8*(t/H)**1.5),0,.40,0,.3);m.add(fire(H)*(t/H)[:]**.8,0,.5,0,.1);m.add(growl(H,60,36)*(t/H)**2,0,.4,0,.2)
    for c in(m.dry,m.wet):c[int((H-.07)*SR):int(H*SR)]*=.1
    m.add(impact(5,240,22,6),H,2.1,0,.4);m.add(metal(2.8,55),H,.55,0,.6);m.add(braam(4.4,27.5,1.1),H+.01,1.0,0,.45);m.add(crack(1),H,1.1,.2,.4);m.add(crack(1),H+.05,.9,-.3,.4);m.add(stereo(rocks,3,120),H+.15,.8,0,.35);m.add(stereo(fire,5)*np.exp(-T(5)/1.8)[:,None],H,1.3,0,.2)
    for i in range(7):m.add(crack(.8),H+.1+i*.115,.5,R.random()*1.6-.8,.4)     # pines snapping
    for x,v in((H+.75,1.2),(H+1.35,.8)):m.add(impact(2,170,34,4),x,v,0,.35);m.add(crack(.8),x,.5,0,.4);m.add(stereo(rocks,1.2,36),x+.05,.6,0,.3)
    d=1.5;m.add(stereo(lambda:bp(nz(d),150,2600)*(1+lp(nz(d),30)*8)*np.exp(-T(d)/.7)),H+1.35,.85,0,.2);m.add(rocks(1.6,60),H+1.5,.5,.3,.3)
    for x,v in((1.65,1),(2.9,.8),(3.8,.6),(4.45,.45),(4.95,.32),(5.3,.22),(5.6,.15)):m.add(tink(v),H+x,.75,.3-x*.1,.6)     # the orb bouncing away
    m.add(ramp(stereo(zapp,5,5),.5,2),H+3.5,.10,0,.6);m.add(ramp(stereo(fire,24),1.5,4),H+2.2,.16,0,.15);m.add(ramp(hum(6.4,58.3,.5),2,2),H+2.8,.10,0,.4)
    q=T(9);m.add(ramp(np.sin(2*np.pi*3350*q)*.5+np.sin(2*np.pi*3371*q)*.4,.6,6)*np.exp(-q/3.5),H+2.6,.06,0,.2)   # ears ringing
    for i in range(16):b=G-1+i*.98-(i*i)*.006;m.add(impact(.5,74,40,2)*.8,b,.42,0,.12);m.add(impact(.4,62,38,2)*.6,b+.24,.30,0,.12)     # his heart
    def breath(d,up):t=T(d);e=np.sin(np.pi*(t/d)**(.7 if up else .4))**1.5;return bp(nz(d),380 if up else 260,2300 if up else 1500)*e
    for b,up,d,v in((G+1.2,1,.7,.5),(G+2.0,0,.9,.7),(G+3.3,1,.5,.4),(G+3.9,0,.35,.8),(G+5.0,1,.8,.5),(G+5.9,0,.9,.6),(G+7.4,1,.6,.45),(G+8.1,0,.8,.6),(G+9.5,1,.6,.4),(G+10.2,0,.9,.6),(G+11.7,1,.6,.35),(G+12.4,0,.8,.45),(G+14,0,.7,.35)):m.add(breath(d,up),b,v*.55,0,.1)
    def scrape(d):t=T(d);return bp(nz(d),220,3000)*np.abs(lp(nz(d),11)*14)*np.sin(np.pi*t/d)+rocks(d,int(d*16))*.4
    for b,d,v in((G+2.2,.8,.6),(G+3.0,.7,.6),(G+6,1.0,.6),(G+7.1,.7,.5),(G+9,1.1,.6),(G+11.2,.8,.5),(G+12.6,.6,.4)):m.add(scrape(d),b,v*.6,R.random()*.6-.3,.12)
    m.add(impact(1,110,40,3),G+4.22,.9,0,.15);m.add(scrape(.5),G+4.2,.7,0,.1)
    d=4.2;t=T(d);m.add(ramp(stereo(lambda:sat(sum(saw(np.full(len(t),55.)*k*(1+.10*np.exp(-t/1.5)),R.random()) for k in(1,1.012,1.5,2.02))*.4,2)*(.6+.4*np.sin(phase(np.full(len(t),6.5))))),1.1,1.4),G+16.1,.30,0,.8);m.add(braam(3.2,36.7,.5),G+16.9,.5,0,.7)
    m.out('crash')
def swat():
    m=Mix(23.2)
    for i in range(7):
        c=2.0+i*.48;e=engine(4.4,34,36)*.7+bp(nz(4.4),200,2600)*.45;m.add(doppler(e,2.2,.34),c-2.2 if c>2.2 else 0,.85 if c>2.2 else .6,0,.2)
    m.add(doppler(wail(6.6),2.6,1.1),0,.55,0,.5);m.add(doppler(wail(6.6,500,1500,3.2),3.3,.9),.4,.35,0,.5);m.add(doppler(np.pad(nz(.3)*0,(0,SR*3))[:SR*3]+impact(3,80,38,2),.3,1),1.6,.5,0,.3)
    d=3.5;m.add(ramp(stereo(engine,d,38,44),.05,.2),3.6,.55,0,.12);m.add(ramp(stereo(lambda:bp(nz(d),120,900)),.05,.2),3.6,.35,0,.1);m.add(ramp(wail(d,620,1250,.35,1.5),.05,.2),3.6,.30,-.3,.4)
    d=3.6;m.add(ramp(stereo(engine,d,30,34),.05,.2),7.0,.28,0,.2);m.add(ramp(stereo(rotor,d),.05,.2),7.0,.55,0,.2);m.add(ramp(wail(d,620,1250,.3,.5),.05,.2),7.0,.26,.2,.6);m.add(ramp(wail(d,700,1400,.22,2),.05,.2),7.0,.18,-.5,.6)
    m.add(doppler(rotor(3.8)*1.2,2.15,.62),10.5,1.5,0,.25);m.add(doppler(rotor(3.8,12.4),2.75,.6),10.5,1.0,0,.25);m.add(doppler(lp(nz(3.8),500)*2.2+bp(nz(3.8),900,5000)*.4,2.2,.4),10.5,.8,0,.3);m.add(ramp(wail(3.6,620,1250,.3,2),.05,.2),10.6,.20,.4,.7)
    d=3.4;m.add(ramp(stereo(engine,d,38,50),.05,.04),14.2,.65,0,.12);m.add(ramp(stereo(rotor,d),.05,.04),14.2,.40,0,.2);m.add(ramp(wail(d,620,1300,.4),.05,.04),14.2,.42,-.3,.4);m.add(ramp(wail(d,500,1500,3.4),.05,.04),14.2,.28,.4,.4);m.add(ramp(stereo(riser,d,1.6),.05,.02),14.2,.45,0,.3);m.add(impact(2.4,150,30,4),17.6,.9,0,.5)
    for a,d in((.15,2.5),(3.75,2.5),(7.05,2.4),(10.75,2.2),(14.35,2.5)):m.add(squelch(d),a,.85,0,.06)
    d=3.0;t=T(d);m.add(ramp(engine(d,11,11),.4,.4),17.8,.22,0,.1)          # quiet, just his truck
    m.add(ramp(wail(2.6,620,1250,.4),1.6,.2),20.5,.30,0,.9);m.add(ramp(stereo(rotor,2.6),1.6,.2),20.5,.35,0,.6);m.add(braam(2.6,36.7,.9),20.8,.9,0,.5);m.add(impact(2.4,120,30,3),20.8,.9,0,.4)
    m.out('swat')

def sfx():
    out=[];tab={};pos=0.
    def put(name,x,peak=.95):
        nonlocal pos
        if x.ndim==1:x=np.stack([x,x],1)
        x=hp(x.T,38);x=(x-.5*lp(x,85,1)+.8*bp(x,350,4200,1)).T;x=x/np.percentile(np.abs(x),99.8);x=np.tanh(x*1.25);x*=peak/np.abs(x).max();n=len(x);x[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))[:,None]
        g=np.zeros((int(.12*SR),2));tab[name]=(round(pos+.12,3),round(n/SR,3));out.extend([g,x]);pos+=.12+n/SR
    def verb(x,w=.3,d=1.2):
        m=Mix(len(x)/SR+d);m.add(x,0,1,0,w);t=T(2.);ir=np.stack([nz(2.)*np.exp(-t/.28),nz(2.)*np.exp(-t/.28)],1);ir/=np.sqrt((ir**2).sum(0));return m.dry+np.stack([fftconvolve(m.wet[:,c],ir[:,c])[:m.n] for c in range(2)],1)
    def laser(d,f0,f1,k,rough):
        t=T(d);f=f1+(f0-f1)*np.exp(-t/(d*.16));x=sat(np.sin(phase(f))+.6*np.sin(phase(f*1.51))+rough*saw(f*.5),3)*np.exp(-t/(d*.30));x+=bp(nz(d),900,9000)*np.exp(-t/.012)*1.3;x+=np.sin(phase(60+220*np.exp(-t/.03)))*np.exp(-t/.07)*k;return x
    for i in range(3):put('laser%d'%i,verb(laser(.34,2900+i*260,170+i*12,1.6,.7),.16,.25))
    for i in range(2):put('foe%d'%i,verb(laser(.42,1300+i*240,70,.9,1.3)+.35*zapp(.42,60),.2,.3))
    put('blast',verb(laser(.8,1900,48,2.4,1.1)+.6*np.pad(crack(1),(0,SR))[:int(.8*SR)]+.5*zapp(.8,80)*np.exp(-T(.8)/.25),.35,.7))
    t=T(1.1);put('missile',verb(bp(nz(1.1),200,4200)*np.minimum(t/.05,1)*np.exp(-t/.45)*(1+.4*np.sin(phase(np.full(len(t),38.))))+.8*laser(1.1,420,90,1.,1.4),.2,.5))
    for i in range(3):
        d=1.3+i*.1;put('small%d'%i,verb(impact(d,170+i*20,38,4)+.5*stereo(fire,d)[:,0]*np.exp(-T(d)/.5)+.35*np.pad(crack(.8),(0,SR*2))[:int(d*SR)],.22,.5),.85)
    for i in range(3):
        d=2.4;put('big%d'%i,verb(impact(d,210,27,5)+.8*stereo(fire,d)[:,0]*np.exp(-T(d)/.8)+.4*np.pad(metal(1.8,60+i*14),(0,SR))[:int(d*SR)]+.5*np.pad(rocks(1.8,40),(int(.1*SR),SR))[:int(d*SR)],.35,.9))
    d=3.6;put('huge',verb(impact(d,240,22,6)*1.2+stereo(fire,d)[:,0]*np.exp(-T(d)/1.2)+.7*np.pad(metal(2.6,48),(0,SR*2))[:int(d*SR)]+.6*np.pad(braam(3.2,27.5,1.),(0,SR))[:int(d*SR)],.45,1.2))
    t=T(.6);put('shield',verb(sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*31*t))*np.exp(-t/q)*a for f,q,a in((310,.22,1),(655,.16,.8),(1190,.10,.6),(2380,.06,.4)))+bp(nz(.6),1500,9000)*np.exp(-t/.03)*1.5+impact(.6,110,50,2)*.8,.3,.5))
    t=T(.25);put('ding',verb(sat(np.sin(2*np.pi*190*t)*np.exp(-t/.03)*2+bp(nz(.25),1800,8000)*np.exp(-t/.018)*1.6,2),.2,.2),.7)
    y=np.concatenate(out);(y*32000).astype(np.int16).tofile('/tmp/x.raw');subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','/tmp/x.raw','-b:a','128k','sfx.mp3']);import json;print(json.dumps(tab))
w=sys.argv[1:] or ['forward','backward','wheel','crash','swat']
for k in w:globals()[k]()
