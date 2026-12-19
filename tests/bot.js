window.BOT=(skill)=>{const x=X1;let gx=0,gy=0;const P=[0,x.s[1],x.s[0]];
 if(skill>0){for(const b of x.shots)if(b.foe){const d=V.sub(P,b.p),tt=V.dot(d,b.v)/V.dot(b.v,b.v);if(tt>0&&tt<.55){const m=V.sub(V.add(b.p,V.mul(b.v,tt)),P),r=Math.hypot(m[1],m[2]);if(r<2.3){const w=(2.3-r)/(tt+.15)*skill;gx-=(m[2]||.1)/(r+.1)*w;gy-=(m[1]||.1)/(r+.1)*w;}}}
 if(x.tgt||x.foes[0]){const f=x.tgt||x.foes[0];gx+=(f.p[2]*.7-x.s[0])*.25;gy+=(f.p[1]*.6-x.s[1])*.25}gx-=x.s[0]*.12;gy-=x.s[1]*.12;
 const ch=x.foes.find(f=>f.ch>1.7&&f.ch<2.3);x.in.clk=ch&&skill>.5?1:0;x.in.fire=x.clk>0?0:1}
 else{gx=Math.sin(x.t*1.1);gy=Math.cos(x.t*.8);x.in.fire=1}
 inp.x+=(clampN(gx,-1,1)-inp.x)*.3;inp.y+=(clampN(-gy,-1,1)-inp.y)*.3;}
;0
