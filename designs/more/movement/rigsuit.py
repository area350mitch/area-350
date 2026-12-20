import sys,json,numpy as np
import suit as S
sys.path.insert(0,'/home/claude/mocap')
from packmv import load,JN,m2q
P0=load('07_01')[2];used=sorted({int(b) for b in np.unique(S.bi[S.bw>.02])});j=JN.index;Lr={'L':'Left','R':'Right'}
mp={'spine1':'Hips','spine2':'LowerBack','spine3':'Spine','spine4':'Spine1','neck':'Neck','head':'Head'};seg={}
for s,t in Lr.items():
    mp.update({f'upperleg_{s}':t+'UpLeg',f'lowerleg_{s}':t+'Leg',f'foot_{s}':t+'Foot',f'toe_{s}':t+'ToeBase',f'shoulder_{s}':t+'Shoulder',f'upperarm_{s}':t+'Arm',f'forearm_{s}':t+'ForeArm',f'hand_{s}':t+'ForeArm'})
    for x,y,u,v in((f'upperleg_{s}',f'lowerleg_{s}',t+'UpLeg',t+'Leg'),(f'lowerleg_{s}',f'foot_{s}',t+'Leg',t+'Foot'),(f'upperarm_{s}',f'forearm_{s}',t+'Arm',t+'ForeArm'),(f'forearm_{s}',f'hand_{s}',t+'ForeArm',t+'Hand')): seg[x]=S.al(S.JP[S.i(y)]-S.JP[S.i(x)],P0[j(v)]-P0[j(u)])
    seg[f'hand_{s}']=seg[f'forearm_{s}']
order=['spine1'];
while len(order)<len(S.CH)+1:
    for k,p in S.CH.items():
        if p in order and k not in order: order.append(k)
R=[]
for k in order:
    fg=k in S.fing;q=m2q(S.ax(S.FW,-S.side[S.fing[k]]*(22 if not S.thumb(k) else 0))[:3,:3] if fg else seg.get(k,np.eye(3)))
    R.append([order.index(S.CH[k]) if k in S.CH else -1,-1 if fg else j(mp[k]),*[round(float(x),4) for x in S.JP[S.i(k)]],*[round(float(x),5) for x in q]])
al=[order.index(S.ALIAS.get(S.names[b],S.names[b])) if S.ALIAS.get(S.names[b],S.names[b]) in order else 0 for b in used]
json.dump(dict(n=order,j=R,b=al,leg=round(float(S.JP[S.i('upperleg_L')][1]-.1),4)),open('/home/claude/mocap/rigsuit.json','w'),separators=(',',':'));print(order,al)
