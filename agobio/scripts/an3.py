import json
exec(open('load.py').read())
A=json.load(open('/tmp/dl/x/dr_EETdiario1_2425.json',encoding='utf-8-sig'))['codelists']['T_ACTIV']
P=P[P.ESTRES.notna()].copy(); P['sx']=P.SEXO.map({'1':'h','6':'m'})
print(P.ACTEST.value_counts(dropna=False).head(5))
for nm,df in [('todos',P),('agob',P[P.agob==1]),('m',P[P.sx=='m']),('h',P[P.sx=='h']),('madres<12 ocup',P[(P.sx=='m')&(P.minkid<12)]),('padres<12',P[(P.sx=='h')&(P.minkid<12)])]:
  s=df.groupby('ACTEST').w.sum(); s=s/df.w.sum()*100
  print('==',nm); print('\n'.join(f'{v:5.1f} {k} {A.get(k,k)}' for k,v in s.sort_values(ascending=False).head(10).items()))
print(P.D_VALORDIA.value_counts())
for g,df in P.groupby('agob'): print(g,(df.groupby('D_VALORDIA').w.sum()/df.w.sum()*100).round(1).to_dict())
