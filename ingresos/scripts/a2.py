import pandas as pd, numpy as np
P=pd.read_pickle('/tmp/an/P2.pkl'); P=P[P.INGRESOSH!='9']
A=P[(P.EDAD>=25)&(P.EDAD<=64)].copy()
A['ocupado']=(A.TRABAJO=='1')|(A.TRAB_AUS=='1')
def W(g,c): return np.average(g[c],weights=g.w)
def share(g,cond): return np.average(cond(g),weights=g.w)*100
cols=['dormir','trabajo','hogar','ninos','deporte','tv','pantallas','cultura','leer_libros','solo_despierto','en_casa','bar_rest','hotel','dispositivo']
for lab,S in [('mujeres 25-64',A[A.SEXO=='6']),('hombres 25-64',A[A.SEXO=='1']),('ocupados 25-64',A[A.ocupado]),('ocupadas mujeres',A[A.ocupado&(A.SEXO=='6')]),('ocupados hombres',A[A.ocupado&(A.SEXO=='1')])]:
    r=S.groupby('INGRESOSH').apply(lambda g: pd.Series({c:W(g,c) for c in cols})).T.round(0)
    print('\n##',lab,len(S));print(r.to_string())
print('\n## perfiles 25-64 por quintil (%)')
def prof(g):
    return pd.Series({
     'ocupado':share(g,lambda x:x.ocupado),
     'mujer':share(g,lambda x:x.SEXO=='6'),
     'extranjero':share(g,lambda x:x.NACIONAL!='1'),
     'univ':share(g,lambda x:x.ESTUDIOS.fillna('0').astype(int)>=6),
     'teletrab':share(g,lambda x:x.TELETRAB=='1'),
     'teletrab_entre_ocup':np.average((g.TELETRAB=='1')[g.ocupado],weights=g.w[g.ocupado])*100,
     'empleada_hogar':share(g,lambda x:x.HCON_REC=='1'),
     'ayuda_hogar_any':share(g,lambda x:x.HOGAYU=='1'),
     'estres_siempre_frec':share(g,lambda x:x.ESTRES.isin(['1','2'])),
     'insomnio_frec':share(g,lambda x:x.INSOMN.isin(['1','2'])),
     'cansancio_frec':share(g,lambda x:x.CANSAN.isin(['1','2'])),
     'salud_mala':share(g,lambda x:x.SALUD.isin(['3','4','5'])),
     'dia_agradable':share(g,lambda x:x.D_VALORDIA.isin(['1','2'])),
     'dia_desagradable':share(g,lambda x:x.D_VALORDIA.isin(['4','5'])),
     'concilia_mal':np.average(g.CONCILIA[g.ocupado].isin(['4','5']),weights=g.w[g.ocupado])*100,
     'vacaciones_pagadas':np.average((g.VACACIO=='1')[g.ocupado],weights=g.w[g.ocupado])*100,
     'hace_deporte_dia':share(g,lambda x:x.deporte>0),
     'lee_libro_dia':share(g,lambda x:x.leer_libros>0),
     'cultura_dia':share(g,lambda x:x.cultura>0),
     'bar_dia':share(g,lambda x:x.bar_rest>0),
     'viaje_dia':share(g,lambda x:x.D_VIAJE.fillna('').isin(['1','2','3','4','5','6']) ),
     'unipersonal':share(g,lambda x:x.TIPOHOG=='1'),
     'pareja_hijos':share(g,lambda x:x.TIPOHOG=='5'),
     'monoparental':share(g,lambda x:x.TIPOHOG=='3'),
     'edad_media':np.average(g.EDAD,weights=g.w),
     'horas_sem':np.average(pd.to_numeric(g.HORAHAB[g.ocupado],errors='coerce').fillna(0),weights=g.w[g.ocupado]),
    })
print(A.groupby('INGRESOSH').apply(prof).T.round(1).to_string())
print(P.D_VIAJE.value_counts().head(10))
