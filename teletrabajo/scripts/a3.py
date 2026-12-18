exec(open('/tmp/tt/base.py').read())
print('total w',B.w.sum()/1e6)
O=B[B.TELETRAB.isin(['1','6'])].copy()
O['tt']=(O.TELETRAB=='1')
# workdays: Mon-Fri, worked >= 4h
W=O[O.DDIASEM.isin(['1','2'])&(O.m_trabajo>=240)].copy()
fr=W.m_trab_casa/W.m_trabajo
W['dia']=np.where(fr>=0.8,'casa',np.where(fr<=0.2,'fuera','mixto'))
print('workday diaries',len(W)); print(W.groupby('dia').apply(lambda x: pd.Series({'n':len(x),'pct':x.w.sum()/W.w.sum()*100})).round(1))
print('among TT=1:', W[W.tt].groupby('dia').w.sum()/W[W.tt].w.sum())
cols=[c for c in W.columns if c.startswith('m_')]+['despertar','trab_ini','trab_fin','acostarse']
def comp(df,grp):
    r=df.groupby(grp).apply(lambda x: pd.Series({c:np.average(x[c].fillna(x[c].mean()),weights=x.w) for c in cols}))
    return r.T.round(1)
print(comp(W,'dia'))
print('== por sexo')
print(comp(W[W.dia!='mixto'],['SEXO','dia']))
W.to_pickle('/tmp/tt/W.pkl'); O.to_pickle('/tmp/tt/O.pkl')
