from t1 import *
with sync_playwright() as p:
    b,g=page(p,1100,620,(-105.3262,39.6322,1.2))
    def shot(n,lo,la,js=''):
        g.evaluate("p=>{enter(p[0],p[1],p[2])}",[lo,la,0.5]);g.wait_for_function('S.ready',timeout=90000);print(n,g.evaluate(SETTLE));g.evaluate("()=>{"+js+";camNow=null;for(let i=0;i<3;i++)tick(.016,1);$('toast').hidden=true}");g.screenshot(path=n+'.png')
    shot('c1',-105.3268,39.6337,"S.cam=1;S.look=.9")
    shot('c2',-105.3187,39.6331,"S.cam=0;car.yaw+=0")
    shot('c3',-105.2975,39.6540,"door();guy.yaw=S.look;S.look-=.2")
    shot('c4',-105.3440,39.6520,"S.foot=false;hudMode();S.cam=1")
    print('personal words', g.evaluate("localStorage.length"))
    c=g.context;c.unroute_all();c.route(lambda u:'127.0.0.1' not in u,lambda r:r.abort());g.evaluate("localStorage.clear()");g.reload();g.wait_for_timeout(45000);print('offline:',g.evaluate("[$('lmsg').textContent,$('retry').hidden,$('load').hidden]"));b.close()
