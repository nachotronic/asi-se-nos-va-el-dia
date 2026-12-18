import pandas as pd, numpy as np
D='/tmp/eet/x/'
def rp(n): return pd.read_parquet(D+f'md_EET{n}_2425.parquet')
ci=rp('cindiv').drop(columns='FACTORF'); mh=rp('mhogar').drop(columns='FACTORF'); dh=rp('dhogar'); d1=rp('diario1').drop(columns='FACTORF')
P=pd.read_parquet('/tmp/tt/person.parquet').reset_index()
k=['IDHOGAR','NPERS']
B=P.merge(ci,on=k,how='left').merge(mh[k+['SEXO','EDAD']],on=k,how='left').merge(d1,on=k,how='left').merge(dh[['IDHOGAR','CCAA','TAMUN','TIPOHOG','NMH','NMH10','INGRESOSH']],on='IDHOGAR',how='left')
B['EDAD']=pd.to_numeric(B.EDAD,errors='coerce')
B['w']=B.FACTORF
def wm(df,col): return np.average(df[col],weights=df.w)
def wshare(df,mask): return (df.w*mask).sum()/df.w.sum()
