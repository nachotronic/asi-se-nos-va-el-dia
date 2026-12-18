import pandas as pd, numpy as np
F={'1':4/7/.25,'2':1/7/.25,'3':1/7/.25,'4':1/7/.25}
W=pd.read_pickle('W.pkl'); O=pd.read_pickle('O.pkl')
for d in (W,O): d['w0']=d.w; d['w']=d.w*d.DDIASEM.map(F)
print('TT%',100*(O.w*O.tt).sum()/O.w.sum(), 'todos',100*(O.w*(O.JOR_TELETRAB=='1')).sum()/O.w.sum())
print(O.groupby('INGRESOSH').apply(lambda x:100*(x.w*x.tt).sum()/x.w.sum()).round(1).to_dict())
print(O.groupby('SEXO').apply(lambda x:100*(x.w*x.tt).sum()/x.w.sum()).round(1).to_dict())
print(O.groupby('CCAA').apply(lambda x:100*(x.w*x.tt).sum()/x.w.sum()).round(1).to_dict())
print(O.groupby('TAMUN').apply(lambda x:100*(x.w*x.tt).sum()/x.w.sum()).round(1).to_dict())
oc=O.groupby('ISCO').apply(lambda x:100*(x.w*x.tt).sum()/x.w.sum()).round(1)
print(oc[['25','24','21','35','26','12','33','42','23','22','52','71','51','83','91']].to_dict())
T=W[W.tt&(W.dia!='mixto')]
cols=['m_dormir','m_comer','m_hogar','m_cuidados','m_compras','m_deporte','m_ocio','m_pantallas','m_social','m_trabajo','m_tray_trabajo','m_solo','m_pareja','despertar','acostarse']
r=T.groupby('dia').apply(lambda x: pd.Series({c:np.average(x[c].fillna(x[c].mean()),weights=x.w) for c in cols})).T
r['diff']=r.casa-r.fuera; print(r.round(1))
print(T.groupby(['SEXO','dia']).apply(lambda x:np.average(x.m_hogar,weights=x.w)).round(1))
k=T[T.NMH10.astype(float)>0]; print('kids',k.groupby('dia').apply(lambda x:np.average(x.m_menores,weights=x.w)).round(1).to_dict())
print('dias TT', (W[W.tt].groupby('dia').w.sum()/W[W.tt].w.sum()).round(3).to_dict())
H=O[O.ISCO.str[0].isin(list('1234'))].copy()
H['g']=np.where(~H.tt,'0',np.where(H.JOR_TELETRAB=='1','3','2'));H.loc[H.tt&(H.JOR_TELETRAB=='4'),'g']='1'
def sh(x,col,vals):
    m=x[col].notna()&(x[col]!='');return 100*(x.w*x[col].isin(vals)).sum()/(x.w*m).sum()
print(H.groupby('g').apply(lambda x: pd.Series({'conc':sh(x,'CONCILIA',['1','2']),'est':sh(x,'ESTRES',['1','2'])})).round(1))
