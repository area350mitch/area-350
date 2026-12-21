import sys
from t1 import *
D=1/12
with sync_playwright() as p:
    b,g=page(p,390,844);g.evaluate(SETTLE);g.wait_for_function("TK&&SU");ev=g.evaluate;n=[0]
    def shot(): g.screenshot(path='vf/a/%05d.jpg'%n[0],type='jpeg',quality=85);n[0]+=1
    ev("setInterval=()=>0;$('sheet').hidden=true;GD=null;J.tours={asked:1,engine:1,time:1};S.gx=1")
    ev("scene1()");g.wait_for_function("X1",timeout=60000);ev("setTimeout=()=>0");g.add_style_tag(content='#white{display:none!important}')
    ev("X1.p=S1P.indexOf('grab');s1Start();white(0)")
    while ev("X1&&S1P[X1.p]=='grab'&&X1.t<13.5"):
        ev(f"s1Tick({D},0)");shot()
    b.close()
