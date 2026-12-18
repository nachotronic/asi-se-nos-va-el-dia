import pandas as pd, numpy as np
O=pd.read_pickle('/tmp/tt/O.pkl')
H=O[O.ISCO.str[0].isin(list('1234'))].copy()
H['g']=np.where(~H.tt,'0 presencial',np.where(H.JOR_TELETRAB=='1','3 todo','2 hibrido' ))
H.loc[H.tt&(H.JOR_TELETRAB=='4'),'g']='1 ocasional'
def sh(x,col,vals): return 100*(x.w*x[col].isin(vals)).sum()/(x.w*(x[col].notna()&(x[col]!=''))).sum()
r=H.groupby('g').apply(lambda x: pd.Series({'n':len(x),
 'estres siempre/frec':sh(x,'ESTRES',['1','2']),'cansancio s/f':sh(x,'CANSAN',['1','2']),'insomnio s/f':sh(x,'INSOMN',['1','2']),
 'concilia muy bien/bien':sh(x,'CONCILIA',['1','2']),'concilia mal/muy mal':sh(x,'CONCILIA',['4','5']),'procras s/f':sh(x,'PROCRAS',['1','2'])}))
print(r.round(1))
for s in ['1','6']:
  print('sexo',s); print(H[H.SEXO==s].groupby('g').apply(lambda x: pd.Series({'n':len(x),'concilia bien':sh(x,'CONCILIA',['1','2']),'estres':sh(x,'ESTRES',['1','2'])})).round(1))
# all occupations
O['g']=np.where(O.tt,'tt','no')
print(O.groupby('g').apply(lambda x: pd.Series({'concilia bien':sh(x,'CONCILIA',['1','2']),'estres':sh(x,'ESTRES',['1','2']),'cans':sh(x,'CANSAN',['1','2'])})).round(1))
# income by sex x quintile
print(O.groupby(['INGRESOSH']).apply(lambda x: pd.Series({'tt':100*(x.w*x.tt).sum()/x.w.sum(),'todos':100*(x.w*(x.JOR_TELETRAB=='1')).sum()/x.w.sum()})).round(1))
# CCAA labels
import json
cl=json.load(open('/tmp/eet/x/dr_EETdhogar_2425.json',encoding='utf-8'))['codelists']
print(cl['T_CCAA']); print(cl['T_TMUN'])
