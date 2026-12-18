import pandas as pd, numpy as np
d=pd.read_pickle('/tmp/d24.pkl')
d=d.sort_values(['IDHOGAR','NPERS','INTERVALO'])
d['k']=d.IDHOGAR+d.NPERS
keys=d.k.values[::144]; assert (d.groupby('k').size()==144).all()
A=d.APRIN.values.reshape(-1,144)
S=(d.D_SOLO.values=='1').reshape(-1,144)
L=d.LUGAR.values.reshape(-1,144)
DV=(d.DISPO.values=='1').reshape(-1,144)
W={c:(d[c].values=='1').reshape(-1,144) for c in ['D_PAREJA','D_PADRES','D_MENOR18','D_OTRADUL','D_FLIAOTRHOG','D_OTROS']}
P=pd.DataFrame({'k':keys,'day':d.DDIASEM.values[::144],'w':d.FACTORF.astype(float).values[::144]})
rd=lambda f:pd.read_csv(f'/tmp/dl/x/CSV/{f}',sep='\t',dtype=str)
mh=rd('EETmhogar_2425.tab');mh['k']=mh.IDHOGAR+mh.NPERS
ci=rd('EETcindiv_2425.tab');ci['k']=ci.IDHOGAR+ci.NPERS
dh=rd('EETdhogar_2425.tab')
P=P.merge(mh[['k','IDHOGAR','SEXO','EDAD','PARENTESCO','NACTO']],on='k',how='left').merge(ci[['k','IRELACTIV','ECIVIL','VIV_PAREJA','SALUD','LIMITADO','ESTRES','INSOMN','CANSAN','ESTUDIOS','TELETRAB','TIPO_ENTREV_DI']],on='k',how='left').merge(dh[['IDHOGAR','CCAA','TAMUN','TIPOHOG','NMH','INGRESOSH']],on='IDHOGAR',how='left')
P['EDAD']=P.EDAD.astype(int)
np.savez('/tmp/work/a24.npz',A=A,S=S,L=L,DV=DV,**W)
P.to_pickle('/tmp/work/p24.pkl')
print(P.shape, P.TIPOHOG.value_counts().to_dict())
print(dh.columns.tolist())
