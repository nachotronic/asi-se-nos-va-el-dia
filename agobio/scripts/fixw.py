import pandas as pd,numpy as np
P=pd.read_pickle('Pfull.pkl'); P=P[P.ESTRES.notna()].copy()
print((P.groupby('day').w.sum()/P.w.sum()).round(3).to_dict())
P['w2']=P.w*P.day.map({'1':4/7,'2':1/7,'3':1/7,'4':1/7})/(P.groupby('day').w.transform('sum')/P.w.sum())
P['sx']=P.SEXO.map({'1':'h','6':'m'})
T=pd.read_pickle('T.pkl'); P=P.merge(T[['estudio']],left_on='k',right_index=True)
pc=lambda d,w: round(float(np.average(d.agob,weights=d[w]))*100,1)
print('total',pc(P,'w'),pc(P,'w2'), {s:(pc(d,'w'),pc(d,'w2')) for s,d in P.groupby('sx')})
for w in ['w','w2']:
  print(w,'niveles',[ (v,round(np.average(d.dormir,weights=d[w])),round(np.average(d.ocio,weights=d[w]))) for v,d in P.groupby('ESTRES')])
  P['cb']=pd.cut(P.carga,[-1,120,240,360,480,600,720,2000])
  print(w,'carga',{s:[pc(dd,w) for _,dd in d.groupby('cb',observed=True)] for s,d in P.groupby('sx')})
  y=P[P.EDAD<25]; print(w,'jov',{s:(round(np.average(d.estudio,weights=d[w])),round(np.average(d.ocio,weights=d[w]))) for s,d in y.groupby('sx')})
