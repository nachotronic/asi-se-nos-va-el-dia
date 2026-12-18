import pandas as pd, numpy as np
D='/tmp/dl/x/CSV/'
def rd(f): return pd.read_csv(D+f,sep='\t',dtype=str,encoding='latin1')
ci=rd('EETcindiv_2425.tab'); mh=rd('EETmhogar_2425.tab'); dh=rd('EETdhogar_2425.tab'); d1=rd('EETdiario1_2425.tab')
for df in (ci,mh,d1): df['k']=df.IDHOGAR+df.NPERS
mh['EDAD']=mh.EDAD.astype(float)
# hijos menores en el hogar para persona de referencia o cónyuge
kids=mh[(mh.PARENTESCO=='02')&(mh.EDAD<18)].groupby('IDHOGAR').EDAD.agg(['count','min'])
P=ci.merge(mh[['k','SEXO','EDAD','PARENTESCO','NACTO']],on='k').merge(dh,on='IDHOGAR',how='left').merge(d1.drop(columns=['IDHOGAR','NPERS','FACTORF']),on='k',how='left')
P=P.merge(kids,left_on='IDHOGAR',right_index=True,how='left')
par=P.PARENTESCO.isin(['00','01'])
P['nkids']=np.where(par,P['count'].fillna(0),0); P['minkid']=np.where(par&(P.nkids>0),P['min'],np.nan)
P['w']=P.FACTORF.astype(float)
for c in ['ESTRES','PROCRAS','INSOMN','CANSAN','CONCILIA','SALUD']: P[c]=pd.to_numeric(P[c],errors='coerce')
P['HORAHAB']=pd.to_numeric(P.HORAHAB,errors='coerce')
P['agob']=P.ESTRES.isin([1,2]).astype(float); P.loc[P.ESTRES.isna(),'agob']=np.nan
