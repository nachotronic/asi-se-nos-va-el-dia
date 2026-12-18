import pandas as pd, numpy as np
P=pd.read_pickle('/tmp/an/P2.pkl'); P=P[P.INGRESOSH!='9']
A=P[(P.EDAD>=25)&(P.EDAD<=64)].copy()
A['no_pagado']=A.hogar+A.ninos+A.cuidar_adultos+A.compras
A['carga']=A.trabajo+A.no_pagado+A.trayectos*0+A.estudios
A['libre']=1440-A.dormir-A.comer-A.aseo-A.enfermo-A.trabajo-A.estudios-A.hogar-A.compras-A.ninos-A.cuidar_adultos-A.voluntariado-A.trayectos
for s,n in [('6','M'),('1','H')]:
  g=A[A.SEXO==s]
  print(n, g.groupby('INGRESOSH').apply(lambda x: pd.Series({c:np.average(x[c],weights=x.w) for c in ['trabajo','no_pagado','carga','libre']})).T.round(0).to_string())
print(A.groupby('INGRESOSH').size())
print(A[A.DDIASEM.isin(['3','4'])&((A.TRABAJO=='1'))].groupby('INGRESOSH').size())
