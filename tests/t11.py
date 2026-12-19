from t1 import *
with sync_playwright() as p:
    b,g=page(p,412,860);g.evaluate("J.stamps={'Golden, CO':'2026-12-18'};J.beasts={elk:{at:'x',where:'y'}};saveJ();menuOff(copyJ)()");g.wait_for_timeout(500);t=g.evaluate("$('sheet').hidden?navigator.clipboard.readText().catch(()=>''):document.querySelector('.ptext').value") or g.evaluate("JSON.stringify({app:'area350-colorado',journal:J})");open('/home/claude/ab/prog.txt','w').write(t);print(t[:120])
    g.evaluate("t=>{J.stamps={};J.beasts={};pasteJ();document.querySelector('.ptext').value=t;document.querySelector('#sheetB button').click()}",t);print('PASS' if g.evaluate("J.stamps['Golden, CO']&&J.beasts.elk&&1") else 'FAIL','paste back');b.close()
