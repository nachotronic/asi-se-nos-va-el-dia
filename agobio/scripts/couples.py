exec(open('load.py').read())
d=pd.read_csv('/tmp/dl/x/CSV/EETdiario2_2425.tab',sep='\t',dtype=str,encoding='latin1',usecols=['IDHOGAR','NPERS','INTERVALO','APRIN','DDIASEM'])
d['k']=d.IDHOGAR+d.NPERS
seq=d.sort_values(['k','INTERVALO']).groupby('k').agg(a=('APRIN',lambda s:list(s.fillna('000').str.zfill(3))),day=('DDIASEM','first'))
P=P.merge(seq,left_on='k',right_index=True)
T=pd.read_pickle('T.pkl'); T['carga']=T[['trabajo','hogar','compras','cuidados','estudio','trayectos']].sum(1)
P=P.merge(T[['carga','trabajo','hogar','cuidados','ocio','dormir']],left_on='k',right_index=True)
P.to_pickle('Pfull.pkl')
c=P[P.PARENTESCO.isin(['00','01'])&(P.IRELACTIV=='1')&(P.minkid<10)&(P.day=='1')]
g=c.groupby('IDHOGAR')
rows=[]
for h,df in g:
  if len(df)!=2 or set(df.SEXO)!={'1','6'}: continue
  m=df[df.SEXO=='6'].iloc[0]; f=df[df.SEXO=='1'].iloc[0]
  if m.ESTRES in (1,2) and f.ESTRES in (4,5) and abs(m.carga-f.carga)<=60 and m.carga>=600:
    rows.append((h,m.EDAD,f.EDAD,m.ESTRES,f.ESTRES,m.carga,f.carga,m.trabajo,f.trabajo,m.hogar+m.cuidados,f.hogar+f.cuidados,m.ocio,f.ocio,m.dormir,f.dormir,m.nkids,m.minkid,m.JOR_COMP,f.JOR_COMP,m.CCAA))
print(len(rows))
for r in rows: print(r)
