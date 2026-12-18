import pandas as pd, numpy as np
P=pd.read_pickle('/tmp/an/P.pkl'); P=P[P.INGRESOSH!='9']
A=P[(P.EDAD>=25)&(P.EDAD<=64)].copy()
A['libre']=1440-A.dormir-A.comer-A.aseo-A.enfermo-A.trabajo-A.estudios-A.hogar-A.compras-A.ninos-A.cuidar_adultos-A.voluntariado-A.trayectos
A['pobre_t']=A.libre<170
for lab,S in [('todos',A),('M',A[A.SEXO=='6']),('H',A[A.SEXO=='1'])]:
  print(lab,S.groupby('INGRESOSH').apply(lambda g: round(np.average(g.pobre_t,weights=g.w)*100,1)).to_dict(), round(np.average(S.pobre_t,weights=S.w)*100,1))
for lab,S in [('todos lab',A[~A.DDIASEM.isin(['3','4'])])]:
  print(lab,S.groupby('INGRESOSH').apply(lambda g: round(np.average(g.pobre_t,weights=g.w)*100,1)).to_dict())
