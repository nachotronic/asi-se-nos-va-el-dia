import pandas as pd, numpy as np, json
exec(open('/tmp/tt/person.py').read().split("m={c:cat(c)")[0])
W=pd.read_pickle('/tmp/tt/W.pkl'); W['w']=W.w*W.DDIASEM.map({'1':4/7/.25,'2':1/7/.25})
T=W[W.tt&(W.dia!='mixto')]
mp={'dormir':'d','comer':'c','aseo':'a','trabajo':'t','trabajo_otro':'t','estudios':'e','hogar':'h','compras':'p','cuidados':'f','social':'s','deporte':'x','pantallas':'v','ocio':'o','tray_trabajo':'y','tray_otros':'y','nc':'a'}
rng=np.random.default_rng(7);out={}
for d in ['casa','fuera']:
    x=T[T.dia==d]; idx=rng.choice(len(x),100,replace=True,p=(x.w/x.w.sum()).values)
    keys=x.iloc[idx][['IDHOGAR','NPERS']]
    sub=d2.merge(keys.drop_duplicates(),on=['IDHOGAR','NPERS'])
    sub['c']=sub.APRIN.map(lambda a:mp[cat(a)]); sub['s']=np.where((sub.D_SOLO=='1')&(sub.c!='d'),'1','0')
    sub=sub.sort_values('INTERVALO')
    seq={k:(''.join(g.c),''.join(g.s)) for k,g in sub.groupby(['IDHOGAR','NPERS'])}
    out[d]=[seq[(r.IDHOGAR,r.NPERS)] for r in keys.itertuples()]
    print(d,len(out[d]),len(out[d][0][0]))
json.dump(out,open('/tmp/tt/sim.json','w'),separators=(',',':'))
