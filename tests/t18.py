from t1 import *
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':390,'height':780},timezone_id='America/Denver');c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1';localStorage['a350co.look']='\"neon\"'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready&&SU',timeout=80000);g.evaluate("S.stop=true");g.evaluate(SETTLE)
    print(g.evaluate("[look,Object.values(LOOKS)]"));g.evaluate("clockOf=()=>Date.parse('2026-12-18T19:00:00Z');skyTick();WX.kind='clear';for(let i=0;i<90;i++)blend(.1);herd.length=0;animals=()=>{};door();document.querySelectorAll('body>*:not(canvas)').forEach(e=>e.style.opacity=0)")
    # real steps: walk with the stick pushed, drawn from the side; planted foot must not slide
    out=Image.new('RGB',(8*240,2*400))
    for r,run in enumerate((0,1)):
        g.evaluate("run=>{guy.x=car.x-Math.sin(car.yaw)*-7;guy.z=car.z+Math.cos(car.yaw)*-7;guy.yaw=car.yaw;guy.v=run?6.2:2.1;guy.y=world.ground(guy.x,guy.z);S.look=guy.yaw+Math.PI-1.45;S.tilt=.06;SU.ph=0;for(let i=0;i<30;i++){SU.at=1e6+i*50-50;suitPose(1e6+i*50)}SU.ph=0}",run)
        Z=[]
        for k in range(48):
            Z.append(g.evaluate("k=>{const dt=1/60;guy.x+=Math.cos(guy.yaw)*guy.v*dt;guy.z+=Math.sin(guy.yaw)*guy.v*dt;SU.at=2e6+k*1000;const q=SU.at;suitPose(q+1000/60);window.D=(window.D||0)+guy.v*dt;let o=[];for(const s of [1,-1]){let y=9,z=0,n=0;for(let i=0;i<SU.h.n;i++){const a=SU.v[i*9+1];if(SU.P[i*3+1]<.05&&SU.P[i*3]*s>0){if(a<y)y=a;z+=SU.v[i*9+2];n++}}o.push([y,z/n+D])}return o}",k))
            if k%6==0:
                g.evaluate("()=>{const a=suitPose;suitPose=()=>{};guy.y=world.ground(guy.x,guy.z);camNow=null;render(1,.016);suitPose=a}" ) if False else g.evaluate("()=>{camNow=null;const n=performance.now;performance.now=()=>SU.at;render(1,.016);performance.now=n}");g.screenshot(path='x.png');out.paste(Image.open('x.png').crop((75,300,315,700)),(k//6*240,r*400))
        sl=[]
        for f in(0,1):
            for a,c2 in zip(Z,Z[1:]):
                if a[f][0]<.015 and c2[f][0]<.015: sl.append((c2[f][1]-a[f][1])*60)
        print('run' if run else 'walk','planted foot slide m/s',round(sum(sl)/max(1,len(sl)),2),len(sl))
    out.save('/tmp/wk.png');b.close()
