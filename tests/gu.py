s=open('/home/claude/cotest/as.py').read();i=s.index("    tm('2026-08-18T19:00:00Z');run(6);sh('day')");j=s.index("    b.close()",i)
s=s[:i]+"""    g.set_viewport_size(dict(width=720,height=720))
    ev("S.foot=true;hudMode();J.hat=null;J.pet=null;(()=>{const r=planetRoom('moon');r.draw=()=>{};r.glass=()=>{};r.back=1.75;r.near=.12;r.floor=()=>0;r.solid=()=>false;r.light=()=>({bg:[0,0,0],sun:[1.5,1.6,1.9],amb:[.35,.4,.55],gnd:[.15,.1,.3],lamp:0,fog:[1/9000,900]});enterRealm(r)})()");run(8);ev("guy.yaw=0;S.look=Math.PI+.28;S.tilt=.02;guy.y=-.22");run(1);ev("guy.yaw=0");sh('guyraw')
"""+s[j:]
exec(s)
