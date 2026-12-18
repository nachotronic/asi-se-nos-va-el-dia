import pandas as pd, numpy as np, json
exec(open('/tmp/tt/person.py').read().split("m={c:cat(c)")[0].replace("d2=rp('diario2')","d2=rp('diario2')"))
W=pd.read_pickle('/tmp/tt/W.pkl')
W['w']=W.w*W.DDIASEM.map({'1':4/7/.25,'2':1/7/.25})
T=W[W.tt&(W.dia!='mixto')][['IDHOGAR','NPERS','dia','w','SEXO']]
x=d2.merge(T,on=['IDHOGAR','NPERS'])
m={c:cat(c) for c in x.APRIN.unique()}
x['cat']=x.APRIN.map(m); x['slot']=x.INTERVALO.astype(int)-1
x.loc[x.cat=='trabajo_otro','cat']='trabajo'
x.loc[x.cat.isin(['tray_trabajo','tray_otros']),'cat']='trayectos'
out={}
for d in ['casa','fuera']:
    y=x[x.dia==d]
    tw=y.groupby('slot').w.sum()
    pv=y.pivot_table(index='slot',columns='cat',values='w',aggfunc='sum').fillna(0).div(tw,axis=0)
    solo=y[(y.D_SOLO=='1')&(y.cat!='dormir')].groupby('slot').w.sum().reindex(range(144)).fillna(0)/tw
    casa=y[y.LUGAR=='10'].groupby('slot').w.sum().reindex(range(144)).fillna(0)/tw
    out[d]={'cats':{c:[round(v,4) for v in pv[c]] for c in pv.columns},'solo':[round(v,4) for v in solo],'encasa':[round(v,4) for v in casa],'n':int(y[['IDHOGAR','NPERS']].drop_duplicates().shape[0])}
json.dump(out,open('/tmp/tt/perfiles.json','w'))
for d in out:
  s=out[d]['cats']
  for h in [6,7,8,9,13,15,18,22]:
    i=(h-4)*6
    print(d,h,{k:round(v[i]*100) for k,v in s.items() if v[i]>0.05}, 'solo',round(out[d]['solo'][i]*100))
