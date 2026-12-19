from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;setInterval=()=>0;0")
    for k in['horse','bike','balloon','kayak']:
        ev(f"startRide('{k}')")
        for i in range(8):
            ev("for(let i=0;i<10;i++)tick(.05,performance.now()/1000)")
        print(k,ev("JSON.stringify([guy.x,guy.z,guy.y,car.x,RI&&[RI.v,RI.yaw,RI.vy,RI.alt],S.look,SKY.wind,WX.gust,WX.wind])"));ev("RI&&endRide(true)")
    b.close()
