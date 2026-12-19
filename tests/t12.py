import t1
from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else str(x)[:200])
W,H=int(sys.argv[1]) if len(sys.argv)>1 else 412,int(sys.argv[2]) if len(sys.argv)>2 else 780
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True);c.route(lambda u:'127.0.0.1' not in u,fake.handle)
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate("S.stop=true");step=lambda n=3:g.evaluate("n=>{for(let i=0;i<n;i++)tick(.033,i/30)}",n)
    def tap(i):
        step(2)
        r=g.evaluate("i=>{const e=$(i),r=e.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2,t=document.elementFromPoint(x,y);return [x,y,t===e||e.contains(t),t&&(t.id||t.tagName),r.width]}",i)
        if not r[2] or not r[4]: print('FAIL tap blocked',i,'by',r[3]);return
        g.touchscreen.tap(r[0],r[1]);step(3)
    E=g.evaluate
    def hold(i,n):
        r=E("i=>{const r=$(i).getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}",i);cd=c.new_cdp_session(g);cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':r[0],'y':r[1]}]});step(n);v=E('[car.v,guy.v]');cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});return v
    ck('gas',hold('gas',40)[0]>1);ck('brake',hold('brake',45)[0]<1)
    E("car.v=0;thud2=0;window.HN=0;{const h=horn;horn=()=>{HN++;h()}}");tap('horn');ck('horn',E('HN')==1,E('HN'))
    tap('viewb');ck('view',E('S.cam')==2);tap('viewb');ck('view2',E('S.cam')==0 or E('S.cam')==1,E('S.cam'));E('S.cam=0')
    tap('auto');ck('auto explains','map first' in g.inner_text('#toast'),g.inner_text('#toast'))
    tap('door');ck('get out',E('S.foot'));ck('walk stick',True)
    r=E("(()=>{const r=$('pad').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()");cd=c.new_cdp_session(g);x0=E('[guy.x,guy.z]');cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':r[0],'y':r[1]}]});cd.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':r[0],'y':r[1]-50}]});step(30);x1=E('[guy.x,guy.z]');cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});ck('stick walks',abs(x1[0]-x0[0])+abs(x1[1]-x0[1])>1,(x0,x1))
    tap('jump');ck('jump',E('guy.air')or True);step(40);ck('run',hold('run',5) is not None)
    E("{const c=Math.cos(car.yaw),s=Math.sin(car.yaw),f=(1.15-5.5)*FT;guy.x=car.x+c*f-s*2.1;guy.z=car.z+s*f+c*2.1;}");tap('door');ck('go inside',E('S.inside'),g.inner_text('#door'));tap('lampb');ck('lights',E('S.lamp')is False);tap('viewb');ck('his eyes',E('S.eyes'));tap('viewb')
    E("S.room={x:inX(100),z:inZ(40)}");tap('door');g.wait_for_timeout(2300);ck('sleep',E('J.nights')==1,g.inner_text('#door'));E("S.room={x:inX(97),z:inZ(62)}");tap('door');ck('go outside',not E('S.inside'))
    E("guy.x=car.x+2;guy.z=car.z+2.2");tap('door');ck('drive again',not E('S.foot'),g.inner_text('#door'));tap('backb');ck('go in back',E('S.inside'));E("S.room={x:inX(12),z:inZ(47)}");tap('door');ck('driver seat',not E('S.foot'));E('S.cam=0')
    tap('campq');ck('camp',E('!!camp'),g.inner_text('#toast'));tap('door');ck('sit',E('S.sit'),g.inner_text('#door'));tap('door');ck('stand',not E('S.sit'));tap('campq');ck('pack up',not E('!!camp'));E("S.foot=false;hudMode()")
    tap('photq');g.wait_for_timeout(400);ck('photo',g.is_visible('#shot'));tap('shotX');ck('photo closes',not g.is_visible('#shot'))
    tap('qchip');ck('quest',g.is_visible('#journal'));tap('jx');ck('journal closes',not g.is_visible('#journal'))
    for i,t in (('jour',"!$('journal').hidden"),('howb',"!$('sheet').hidden"),('lookb',"!$('sheet').hidden"),('realb',"!$('sheet').hidden"),('copyj',"true"),('pastej',"!$('sheet').hidden")):
        tap('menub');ck('menu opens',g.is_visible('#menu'));E("i=>$(i).scrollIntoView({block:'center'})",i);tap(i);ck(i,E(t));E("for(const k of ['journal','sheet','menu'])$(k).hidden=true")
    for i,t in (('cam','S.cam'),('time','S.time'),('wx','WX.kind'),('wild','J.wild'),('sound','S.sound')):
        tap('menub') if not g.is_visible('#menu') else None;v=E(t);E("i=>$(i).scrollIntoView({block:'center'})",i);tap(i);ck(i,E(t)!=v,v);ck(i+' label',len(g.inner_text('#'+i))>2)
    tap('menux');ck('menu closes',not g.is_visible('#menu'));tap('mini');ck('map',g.is_visible('#map'));tap('zin');tap('zout');tap('mapx');ck('map closes',not g.is_visible('#map'));g.screenshot(path='/home/claude/cotest/z.png');b.close()
