import json
exec(open('load.py').read())
T=pd.read_pickle('T.pkl'); T['carga']=T[['trabajo','hogar','compras','cuidados','estudio','trayectos']].sum(1)
T['nopag']=T[['hogar','compras','cuidados']].sum(1)
P=P[P.ESTRES.notna()].merge(T,left_on='k',right_index=True)
P['sx']=P.SEXO.map({'1':'h','6':'m'})
def wavg(df,cols):
  return {c:round(np.average(df[c],weights=df.w),0) for c in cols}
cols=['carga','trabajo','nopag','cuidados','ocio','dormir']
print('por ESTRES (todos):'); 
for g,df in P.groupby('ESTRES'): print(g,wavg(df,cols))
lab=P[P.dia=='1']
print('lun-jue, por ESTRES:')
for g,df in lab.groupby('ESTRES'): print(g,wavg(df,cols))
# ocupados con hijos <12, lun-jue
s=lab[(lab.IRELACTIV=='1')&(lab.minkid<12)]
print('ocupados con hijos<12 lun-jue')
for g,df in s.groupby('sx'): print(g,len(df),wavg(df,cols),'agob',round(np.average(df.agob,weights=df.w)*100,1))
s=lab[(lab.IRELACTIV=='1')&(lab.nkids==0)&(lab.EDAD<45)]
print('ocupados sin hijos <45 lun-jue')
for g,df in s.groupby('sx'): print(g,len(df),wavg(df,cols),'agob',round(np.average(df.agob,weights=df.w)*100,1))
# deciles de carga vs agobio
P['cq']=pd.qcut(P.carga.rank(method='first'),5,labels=False)
print('quintil de carga (todos los dias):')
for g,df in P.groupby('cq'): print(g,round(df.carga.median()),round(np.average(df.agob,weights=df.w)*100,1))
# misma carga, distinto sexo
P['cb']=pd.cut(P.carga,[-1,60,240,420,600,2000])
print(P.groupby(['cb','sx']).apply(lambda d: f"{np.average(d.agob,weights=d.w)*100:.1f} n={len(d)}").unstack())
# 15-24
y=P[(P.EDAD<25)]
print('15-24'); 
for g,df in y.groupby('sx'): print(g,wavg(df,cols+['estudio']),round(np.average(df.agob,weights=df.w)*100,1))
for g,df in y.groupby(['sx','IRELACTIV']): print(g,len(df),round(np.average(df.agob,weights=df.w)*100,1))
# otros indicadores
for c in ['CANSAN','INSOMN','PROCRAS']:
  P[c+'f']=P[c].isin([1,2]).astype(float)
  print(c, {g:round(np.average(df[c+'f'],weights=df.w)*100,1) for g,df in P.groupby('agob')})
# actividad más estresante
A=json.load(open('/tmp/dl/x/dr_EETdiario1_2425.json',encoding='utf-8-sig'))['codelists']['T_ACTIV'] if False else None
