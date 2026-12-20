from conv import *
U='src2/UnvanquishedAssets_res-players_src.dpkdir/models/players/';ex=lambda p:p if os.path.exists(p) else None
def t(d,n):
    q=U+d+'/'+n
    for e in('.png','.jpg'):
        if os.path.exists(q+e): return (q+e,ex(q+'_n'+e),ex(q+'_a'+e),ex(q+'_s'+e))
L=dict(level0=('stand',lambda a,b:t('level0','dretch')),level1=('stand',lambda a,b:t('level1','mantis')),level2=('stand',lambda a,b:t('level2',b.split('/')[-1])),level3=('stand',lambda a,b:t('level3','level3')),level4=('stand',lambda a,b:t('level4',b.split('/')[-1])),builder=('stand',lambda a,b:t('builder','granger')),human_bsuit=('idle',lambda a,b:t('human_bsuit','bsuit')),
 human_male=('idle',lambda a,b:t('human_male',{'armor':'armor','body':'base','head':'head','helmet':'helmet'}[b.split('/')[-1]])))
for d,(w,f) in L.items(): save(f'c2/{d}.json',iqe(U+f'{d}/{d}.iqe',w),0,f)
m=iqe(U+'human_male/human_male.iqe','idle');m['M']=[x for x in m['M'] if x[0] not in('helmet',)];save('c2/human_male_nohelm.json',m,0,L['human_male'][1])
