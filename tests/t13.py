from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,x)
W=dict(code=73,temp=28.4,up=True);hits=[]
def wx(r):
    hits.append(r.request.url)
    r.fulfill(body=json.dumps(dict(current=dict(temperature_2m=W['temp'],weather_code=W['code'],wind_speed_10m=11))),content_type='application/json',headers={'access-control-allow-origin':'*'}) if W['up'] else r.abort()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':390,'height':780},timezone_id='America/Denver');c.route(lambda u:'127.0.0.1' not in u,fake.handle);c.route('**/api.open-meteo.com/**',wx)
    c.add_init_script("localStorage['a350co.spot']='%s';localStorage['a350co.how']='1'"%json.dumps(dict(lon=-105.3187,lat=39.6331,yaw=0)));g=c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto('http://127.0.0.1:8399/index.html');g.wait_for_function('S.ready',timeout=110000);g.evaluate("S.stop=true");g.evaluate(SETTLE);g.wait_for_timeout(1500)
    ck('asked by itself',len(hits)==1 and 'latitude=39.63' in hits[0],hits);ck('snow set',g.evaluate('WX.kind')=='snow',g.evaluate('wxNow()'));ck('line',True,g.inner_text('#sub'))
    for t,e,a in(('2026-12-18T19:00:00Z',27,180),('2026-12-18T08:30:00Z',-65,None),('2026-06-21T19:05:00Z',73.8,180),('2026-12-18T23:37:00Z',-.3,240)):
        r=g.evaluate("t=>sunAt(Date.parse(t),-105.32,39.63)",t);ck('sun '+t,abs(r[0]-e)<2.5 and(a is None or abs(r[1]-a)<4),r)
    g.evaluate("WX.kind='clear'")
    for n,t in(('dawn','2026-12-18T14:25:00Z'),('noon','2026-12-18T19:00:00Z'),('late','2026-12-18T23:00:00Z'),('dusk','2026-12-18T23:55:00Z'),('night','2026-12-18T08:30:00Z')):
        g.evaluate("t=>{clockOf=()=>Date.parse(t);skyTick();for(let i=0;i<120;i++)blend(.1);S.cam=0;camNow=null;tick(.016,1)}",t);g.screenshot(path=f'sky-{n}.png');print(n,g.evaluate('[S.time,SKY.el.toFixed(1)]'),g.inner_text('#sub'))
    W['up']=False;g.evaluate("realWeather(true)");g.wait_for_timeout(500);ck('keeps last on failure',g.evaluate('SKY.temp')==28 and g.evaluate('SKY.live')==False,g.inner_text('#toast'))
    n=len(hits);g.evaluate("SKY.try=Date.now()-61e3;skyTick()");g.wait_for_timeout(300);ck('retries',len(hits)==n+1)
    W.update(up=True,code=0,temp=41);g.evaluate("$('menu').hidden=false;labels()");g.screenshot(path='sky-menu.png');g.click('#wx');g.wait_for_timeout(500);ck('tap refreshes',g.evaluate('WX.kind')=='clear',g.inner_text('#toast'));g.evaluate("$('menu').hidden=false");g.click('#time');ck('time tap',True,g.inner_text('#toast'))
    g.evaluate("$('menu').hidden=true;door();makeCamp()");ck('camp keeps real time',g.evaluate("skyTick(),S.time")=='night');print(E);b.close()
