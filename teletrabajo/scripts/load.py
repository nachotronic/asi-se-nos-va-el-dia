import pandas as pd, numpy as np
D='/tmp/eet/x/'
def rp(n): return pd.read_parquet(D+f'md_EET{n}_2425.parquet')
ci=rp('cindiv'); mh=rp('mhogar'); dh=rp('dhogar'); d1=rp('diario1'); d2=rp('diario2')
for df in (ci,mh,dh,d1,d2): print(df.shape, df.dtypes.iloc[:4].to_dict())
print(ci[['TELETRAB','JOR_TELETRAB','TRABCASA','IRELACTIV']].head())
print(d2[['INTERVALO','LUGAR','APRIN','D_SOLO','FACTORF']].head())
