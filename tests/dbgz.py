from t1 import *
with sync_playwright() as p:
    b,g=page(p,390,844);ev=g.evaluate;g.wait_for_function("SU");ev("$('sheet').hidden=true;0")
    print(ev("(()=>{window.EN=[];enter=async(...a)=>{EN.push(a)};skiAt(SKI_[0]);return JSON.stringify([SKI_[0],EN])})()") if ev("typeof SKI_!='undefined'") else 'no list')
    b.close()
