from t1 import *
def ck(n,c,x=''):print('PASS' if c else 'FAIL',n,'' if c else x,flush=True)
with sync_playwright() as p:
    b,g=page(p,412,860);T="for(let i=0;i<4;i++)tick(.016,1);"
    def sh(n):g.screenshot(path=f'/home/claude/cotest/sv{n}.png')
    g.evaluate("$('sheet').hidden=true;GD=null;keep.set('how',1);$('toast').hidden=true;$('menu').hidden=true;delete J.askedSpark;delete J.act;J.cash=777;J.tours={asked:1};"+T+T);
    g.evaluate("for(let i=0;i<60;i++)tick(.016,1)");ck('first time sheet',not g.evaluate("$('sheet').hidden") and 'starts over' in g.inner_text('#sheet'),g.evaluate("JSON.stringify([busyNow(),!!GD,J.askedSpark,$('menu').hidden,$('sheet').innerText.slice(0,80)])"));sh(1)
    g.evaluate("$('sheet').hidden=true;J.act={s1:1,s2:1};saveJ();journal('Story')");sh(2);ck('restart button',g.locator('#jbody >> text=Restart the story').count()==1)
    g.evaluate("putAway()");ck('saved copy',g.evaluate("keep.get('save.me').journal.cash")==777)
    ck('no name refused',g.evaluate("newPlayer('  ');players().length")==1)
    def swap(js):
        with g.expect_navigation(timeout=60000):g.evaluate(js)
        g.wait_for_function('S.ready',timeout=110000);g.evaluate("S.stop=true;$('sheet').hidden=true")
    swap("$('journal').hidden=true;newPlayer('Sam')");r=g.evaluate("[J.cash,J.act||null,isGuest(),whoNow(),players().length]");ck('new player fresh',r[0]==40 and not r[1] and r[2] and r[4]==2,r)
    g.evaluate("J.cash=55;J.act={s1:1};saveJ();journal('Story')");sh(3)
    swap("$('journal').hidden=true;openSave('me')");r=g.evaluate("[J.cash,J.act,isGuest(),whoNow()]");ck('mine back',r[0]==777 and r[1].get('s2') and not r[2],r)
    g.evaluate("restartStory()");sh(4);g.locator('#sheet >> text=Yes, from the beginning').click();g.wait_for_function('X1',timeout=90000);r=g.evaluate("[J.act,J.actOld,J.cash]");ck('restarted',not r[0].get('s1') and r[1]['s2'] and r[2]==777,r)
    g.evaluate("s1Quit();for(let i=0;i<5;i++)tick(.016,1);$('sheet').hidden=true;journal('Story')");sh(5);ck('undo shown',g.locator('#jbody >> text=Undo the restart').count()==1);g.locator('#jbody >> text=Undo the restart').click();ck('undone',g.evaluate("J.act.s2")==1)
    swap("$('journal').hidden=true;openSave(players()[1].id)");ck('Sam kept',g.evaluate("J.cash")==55,g.evaluate("J.cash"));b.close()
