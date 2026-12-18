import pandas as pd, numpy as np
W=pd.read_pickle('/tmp/tt/W.pkl'); O=pd.read_pickle('/tmp/tt/O.pkl')
cols=['m_dormir','m_comer','m_aseo','m_hogar','m_cuidados','m_compras','m_deporte','m_ocio','m_pantallas','m_social','m_trabajo','m_tray_trabajo','m_tray_otros','m_solo','m_pareja','m_menores','m_amigos','m_dispo','despertar','trab_ini','trab_fin','acostarse']
def comp(df,grp):
    r=df.groupby(grp).apply(lambda x: pd.Series({**{c:np.average(x[c].fillna(x[c].mean()),weights=x.w) for c in cols},'n':len(x)}))
    return r.T.round(1)
T=W[W.tt&(W.dia!='mixto')]
print('== solo teletrabajadores: día en casa vs día fuera'); print(comp(T,'dia'))
print(comp(T,['SEXO','dia']))
H=W[(W.ISCO.str[0].isin(list('1234')))&(W.dia!='mixto')]
print('== cuello blanco (ISCO 1-4) todos'); print(comp(H,'dia'))
# hijos
T2=T.copy(); T2['kids']=T2.NMH10.astype(float)>0
print(comp(T2,['kids','dia']).loc[['m_cuidados','m_hogar','m_menores','n']])
# valor del día
for df,lab in [(T,'TT'),(H,'H')]:
  print(lab, df.groupby('dia').apply(lambda x: pd.Series({'agradable%':100*(x.w*x.D_VALORDIA.isin(['1','2'])).sum()/x.w.sum(),'muy%':100*(x.w*(x.D_VALORDIA=='1')).sum()/x.w.sum()})).round(1))
