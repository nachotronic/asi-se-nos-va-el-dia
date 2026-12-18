import pandas as pd, numpy as np
d=pd.read_csv('/tmp/dl/x/CSV/EETdiario2_2425.tab',sep='\t',dtype=str,encoding='latin1',usecols=['IDHOGAR','NPERS','INTERVALO','APRIN','DDIASEM'])
d['k']=d.IDHOGAR+d.NPERS; a=d.APRIN.fillna('000').str.zfill(3)
c=a.str[0]; c2=a.str[:2]
cat=np.select([a=='011', c=='1', c2.isin(['31','32','33','34','35','37']), c2=='36', c2.isin(['38','39'])|a.isin(['421','422','423','424','425','426','427','428','429']), c=='2', c=='9', c2=='02', c2=='03', a.str[:1].isin(['5','6','7','8'])|c2.isin(['41','42','43','49'])&False],
 ['dormir','trabajo','hogar','compras','cuidados','estudio','trayectos','comer','aseo','ocio'],'otros')
d['cat']=cat
T=d.groupby(['k','cat']).size().unstack(fill_value=0)*10
T['dia']=d.groupby('k').DDIASEM.first()
T.to_pickle('/tmp/work/T.pkl'); print(T.mean(numeric_only=True))
