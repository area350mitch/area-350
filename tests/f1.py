from t1 import *
import sys
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
only=sys.argv[1:];W=lambda k:not only or k in only
with sync_playwright() as p:
    b,g=page(p,390,780);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");g.evaluate("setInterval=()=>0;$('sheet').hidden=true;clockOf=()=>Date.parse('2026-08-18T19:00:00Z');skyTick();WX.kind='clear';animals=()=>{};GD=null;J.tours={asked:1,engine:1,time:1};mibT=1e9;slideT=1e9;copW=1e9;realWeather=()=>{};ckT=1e9")
    run=lambda n=4,d=.05:g.evaluate(f"((n,d)=>{{let t=performance.now()/1000;const r=render;for(let i=0;i<n;i++){{render=i==n-1?r:()=>{{}};tick(d,t+i*d)}}render=r}})({n},{d})")
    def sh(n,k=1):
        g.evaluate("if(!CUT)white(0)")
        if k:g.evaluate("$('toast').hidden=true")
        g.screenshot(path=f'/home/claude/cotest/n_{n}.png')
    ev=g.evaluate
    if W('ride'):
        for k in ['horse','snow','bike','balloon']:
            ev(f"startRide('{k}')");run(5);ck('on '+k,ev("RI&&RI.k")==k);ev("inp.run=1");run(60 if k!='balloon' else 160);ev("S.look+=1.5");run(2);sh('A_'+k);print(k,ev("[RI.v,RI.far,RI.alt]"));ev("inp.run=0")
            if k=='balloon':ev("RI.alt=0;RI.heat=-1;RI.vy=0")
            run(2);ev("endRide(true)");run(2)
        ev("startRide('kayak')");run(6);
        if ev("!!RI"):
            ev("inp.run=1");run(40);ev("S.look+=.6");run(2);sh('A_kayak');print('kayak',ev("[RI.v,RI.far]"));ev("inp.run=0;endRide(true)")
        else:print(g.inner_text('#sheetT'));ev("$('sheet').hidden=true")
        ev("if(!S.foot)door0();S.anim=null;jetpack();inp.jet=1");run(40);sh('A_jet');print('jet',ev("[guy.y-world.land(guy.x,guy.z),JET.f]"));ev("inp.jet=0");run(80);ev("jetpack()")
    if W('moves'):
        ev("S.foot=true;hudMode();guy.x=car.x+7;guy.z=car.z+7;guy.y=world.land(guy.x,guy.z);guy.yaw=S.look;J.hat='cowboy'");run(6)
        for k,n in [('wave',16),('dance',30),('flip',12),('flex',24)]:
            ev(f"move('{k}')");run(n);sh('B_'+k)
            ev("MV=null");run(8)
        ev("J.pet='steg'");run(30);ev("S.look=guy.yaw+2.4");run(2);sh('B_pet');ev("J.pet='blob';PT2=null");run(30);sh('B_blob');ev("J.hat='santa'");run(2);ev("J.pet=null")
    if W('truck'):
        ev("S.foot=false;hudMode();toRoad(0,0,0);camNow=null;car.v=8;hitch('boat')");run(16);ev("S.cam=0;S.look=.9;$('toast').hidden=true");run(2);sh('C_tow');ev("TOW=null;hitch('flat')");run(10);ev("S.look=-.9");run(1);sh('C_flat');ev("TOW=null;S.look=0")
        ev("toRoad(0,0,0);car.v=0");ck('slide',ev("slide(60)||slide(110)"));ev("car.v=0");run(90);ev("S.foot=true;hudMode();guy.x=SLIDE.x-Math.cos(car.yaw)*9;guy.z=SLIDE.z-Math.sin(car.yaw)*9;S.look=car.yaw;guy.y=world.land(guy.x,guy.z);camNow=null");run(4);sh('C_slide')
        for i in range(60):
            if not ev("!!SLIDE"):break
            ev("(()=>{const b=SLIDE.l[0];guy.x=b.x+1;guy.z=b.z;guy.y=world.ground(b.x+1,b.z)})()");run(1);ev("(()=>{const a=action();a&&a[1]()})()")
        ck('cleared',ev("J.slides")==1);ev("S.foot=false;hudMode();J.mud=1;toRoad(0,0,0);car.v=0;S.look=.6");run(3);sh('C_mud');ev("washTruck()");run(60);sh('C_wash');run(120);ck('clean',ev("J.mud")==0)
        ev("WX.kind='clear';driveIn('abduct')");ck('drive-in',ev("!!DIN"));run(50);ev("DIN&&(S.look=DIN.b)");ev("for(let i=0;i<90;i++)blend(.1)");run(3);sh('C_movie');ev("DIN=null;FX.night=0;S.look=0")
        ev("copW=0;car.v=20;COP={x:car.x-18,z:car.z,y:car.y,yaw:car.yaw,v:18,tr:[],k:0,t:0,far:0,lim:11,sp:60}");run(8);ev("S.look=3;S.cam=0;camNow=null");run(2);sh('C_cop');ev("car.v=0;car.x0=car.x;S.look=0");run(140);print(g.inner_text('#sheetT'));ev("$('sheet').hidden=true;COP=null;copW=1e9")
    if W('out'):
        ev("S.foot=true;hudMode();guy.x=car.x+9;guy.z=car.z+9;guy.y=world.land(guy.x,guy.z);POOL={x:guy.x+2,z:guy.z,y:world.land(guy.x+2,guy.z),n:'Test'}");run(4);ev("action()[1]()");run(50);sh('D_spring');ev("action()[1]()");ev("POOL=null")
        ev("cropCircle()");ck('crop',ev("!!CC2"));
        if ev("!!CC2"):
            ev("guy.x=CC2.x;guy.z=CC2.z;guy.y=CC2.y");run(10);ev("S.tilt=.9;S.look=1");run(6);sh('D_crop')
            for r in range(3):
                for i in range(40):
                    run(4)
                    if ev("CC2.st")=='do':break
                for k in ev("CC2.seq.slice()"):
                    ev(f"guy.x=CC2.x;guy.z=CC2.z");run(1);ev(f"guy.x=CC2.P[{k}].x;guy.z=CC2.P[{k}].z");run(1)
            ck('crop won',ev("J.crops")==1,ev("[CC2.r,CC2.st]"));ev("$('memory').hidden=true;$('sheet').hidden=true")
        ev("translator(0)");sh('D_word');ev("$('sheet').hidden=true;CC2=null;S.tilt=.28")
        ev("AU2.force=60;clockOf=()=>Date.parse('2026-12-19T05:00:00Z');skyTick();for(let i=0;i<90;i++)blend(.1);S.look=-1.57;S.tilt=-.1;camNow=null");run(90);sh('D_aurora');ev("AU2.force=0;AU2.k=0;FX.night=0;HO.t=0;fireworks(30)");run(120);ev("S.tilt=-.35");run(3);sh('D_fire');ev("HO.on=0;HO.shells=[];S.tilt=.1;S.foot=false;hudMode();S.look=0;camNow=null");run(70);print('lights',ev("[HO.k,HO.l.length]"));run(2);sh('D_xmas')
    if W('space'):
        ev("enterRealm(caveRoom())");run(6);sh('E_cave');ev("leaveRealm(true)")
        ev("J.pet='blob';enterRealm(planetRoom('moon'))");run(6);sh('E_moon');ev("guy.air=true;guy.vy=5;inp.y=-1");run(40);ev("S.look+=.9;S.tilt=.12");run(2);sh('E_moon2');print('jump',ev("guy.y"));ev("inp.y=0;leaveRealm(true);enterRealm(planetRoom('mars'))");run(30);ev("S.look=2.2;guy.x=-13;guy.z=20");run(12);sh('E_mars');ev("leaveRealm(true);J.pet=null")
        ev("S.foot=false;hudMode();toRoad(0,0,0);car.v=0;cowRun()");ck('cows',ev("!!COWS"));run(30)
        if ev("!!COWS"):
            ev("car.x=COWS.l[0].x+3;car.z=COWS.l[0].z");run(3);ck('beam btn',g.inner_text('#door')=='Beam',g.inner_text('#door'));ev("action()[1]()");run(16);ev("S.look=.8;S.cam=0");run(2);sh('E_cow');run(60);ck('cow up',ev("COWS&&COWS.n")==1)
        ev("COWS=null;if(S.fly)flyMode();S.look=0")
    if W('ski'):
        ev("skiR=0;enter0=enter;enter=async()=>{};skiAt(['Test Hill',39.63,-105.32]).then(()=>skiR=1)");g.wait_for_timeout(500);ck('ski',ev("RI&&RI.k")=='ski');run(90);sh('F_ski');print(ev("[RI.v,RI.drop,RI.gates,SKI.l.length]"));ev("endRide(true);enter=enter0")
        ev("world.maps.forEach(m=>{m.rails=null});(()=>{const m=[...world.maps.values()][0];const o=roadAhead(420);m.rails=[[[o.x-Math.sin(o.yaw)*500,o.z+Math.cos(o.yaw)*500],[o.x,o.z],[o.x+Math.sin(o.yaw)*500,o.z-Math.cos(o.yaw)*500]]]})();S.foot=false;hudMode();trainRace()");ck('train',ev("!!TR2"),g.inner_text('#sheetT'))
        if ev("!!TR2"):
            run(20);ev("(()=>{const q=railAt(TR2,TR2.s);car.x=q[0]+14;car.z=q[2]+14;car.yaw=Math.atan2(-14,-14);car.y=world.ground(car.x,car.z)})()");run(2);sh('F_train')
    for k in ['','ride','truck','out','guy']:
        if W('menu'):ev(f"funSub('{k}')" if k else "adv()");sh('G_'+(k or 'adv'))
    print('gl',ev('gl.getError()'));b.close()
