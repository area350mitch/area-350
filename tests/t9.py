from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x)
with sync_playwright() as p:
    b,g=page(p,412,860);c=g.context;c.grant_permissions(['geolocation'],origin='http://127.0.0.1:8399');c.set_geolocation({'latitude':39.6331,'longitude':-105.3187,'accuracy':8})
    g.evaluate("S.stop=false");g.evaluate("labels();askReal()");ck('asks real or playing','real life' in g.inner_text('#sheet'));g.evaluate("[...document.querySelectorAll('#sheetB button')][1].click()");g.wait_for_timeout(4000)
    g.wait_for_function('S.ready',timeout=60000)
    for i in range(6):
        c.set_geolocation({'latitude':39.6331+.0006*i,'longitude':-105.3187,'accuracy':8});g.wait_for_timeout(2500)
    ck('distance counted',g.evaluate('trip&&trip.d')>.15,g.evaluate('trip&&trip.d'));ck('mode shows',g.inner_text('#mode')=='REAL TRIP');ck('gold stamp',g.evaluate("!!J.real['Evergreen, CO']"))
    la=g.evaluate("world.ll(car.x,car.z)[1]");ck('truck follows GPS',abs(la-39.6361)<.0012,la)
    g.evaluate('endTrip()');ck('trip saved',g.evaluate('J.trips.length')==1 and 'odometer' in g.inner_text('#sheet'));g.evaluate("$('sheet').hidden=true")
    g.evaluate("navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(()=>1)");g.wait_for_timeout(2500);ck('saved for offline',g.evaluate("caches.open('app-5').then(c=>c.keys()).then(k=>k.length)")>=9)
    c.set_offline(True);s.shutdown();g.reload();g.wait_for_timeout(3000);ck('opens with no signal','Area 350' in g.title() and g.evaluate("typeof makeCamp")=='function')
