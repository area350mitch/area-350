from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate
    ev("""$('sheet').hidden=true;J.askedSpark=1;J.cash=55;window.fetch0=fetch;window.fetch=async(u,...a)=>/nominatim|photon/.test(u)?new Response(/nominatim/.test(u)&&/US%20Highway/.test(u)?JSON.stringify([{display_name:'100, US Highway 40, Testville, X',lat:'39.65',lon:'-105.32'}]):'[]'):fetch0(u,...a);journal('Story');0""");g.screenshot(path='bk.png');g.fill('[aria-label="Bunker address"]','100 Highway 40 Testville');ev("$('sheet').hidden=true");g.click('text=Find it');g.wait_for_timeout(5000);print(ev("$('sheet').innerText"));g.click('text=US Highway 40, Testville');print(ev("[J.bunk,J.cash,JSON.parse(localStorage['a350co.journal']).bunk]"));b.close()
