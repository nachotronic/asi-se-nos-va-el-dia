import pandas as pd, numpy as np, json
P02,D02,D09=pd.read_pickle('hist.pkl')
P02=P02[(P02.age>=15)&P02.i37.isin(['1','6'])].copy()
P02['poco']=(P02.i37=='1').astype(float); P02['muy']=(P02.i36=='1').astype(float)
D02=D02[(D02.age>=15)&D02.d4.isin(['1','6'])].copy(); D02['ag']=(D02.d4=='1').astype(float)
pc=lambda d,c: round(float(np.average(d[c],weights=d.w))*100,1)
print('2002 poco tiempo',pc(P02,'poco'),{s:pc(d,'poco') for s,d in P02.groupby('sx')})
print('2002 muy frec agobiado',pc(P02,'muy'),{s:pc(d,'muy') for s,d in P02.groupby('sx')})
print('2002 diario agobiado',pc(D02,'ag'),{s:pc(d,'ag') for s,d in D02.groupby('sx')})
bins=[15,20,25,30,35,40,45,50,55,60,65,70,75,80,200]
P02['eb']=pd.cut(P02.age,bins,right=False,labels=bins[:-1])
E={s:[[int(e),pc(dd,'poco')] for e,dd in d.groupby('eb',observed=True)] for s,d in P02.groupby('sx')}
print(E)
a=P02[(P02.age>=25)&(P02.age<50)]
print('25-49 kid10',{(s,k):pc(d,'poco') for (s,k),d in a.groupby(['sx','kid10'])})
# 2024 equivalent
exec(open('load.py').read())
P=P[P.ESTRES.notna()].copy(); P['sx']=P.SEXO.map({'1':'h','6':'m'})
k10=mh[mh.EDAD<10].groupby('IDHOGAR').size()
P['kid10']=P.IDHOGAR.isin(k10.index)
b=P[(P.EDAD>=25)&(P.EDAD<50)]
print('2024 25-49 kid10',{(s,k):pc(d,'agob') for (s,k),d in b.groupby(['sx','kid10'])})
P['sev']=(P.ESTRES==1).astype(float)
print('2024 siempre',{s:pc(d,'sev') for s,d in P.groupby('sx')})
json.dump({'edad02':E,'sexo02':{s:pc(d,'poco') for s,d in P02.groupby('sx')},'tot02':pc(P02,'poco'),
 'k02':{f'{s}{int(k)}':pc(d,'poco') for (s,k),d in a.groupby(['sx','kid10'])},
 'k24':{f'{s}{int(k)}':pc(d,'agob') for (s,k),d in b.groupby(['sx','kid10'])},
 'muy02':{s:pc(d,'muy') for s,d in P02.groupby('sx')},'n02':len(P02)},open('hist_agob.json','w'))
