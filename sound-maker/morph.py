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
if len(sys.argv)<2:forward();backward()
wheel()
