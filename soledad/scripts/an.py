import pandas as pd, numpy as np
z=np.load('/tmp/work/a24.npz',allow_pickle=True);P=pd.read_pickle('/tmp/work/p24.pkl')
A,S,L,DV=z['A'],z['S'],z['L'],z['DV']
aw=A!='011'
al=S&aw
P['awake']=aw.sum(1)*10;P['alone']=al.sum(1)*10
P['alone_home']=(al&(L=='10')).sum(1)*10
P['alone_dev']=(al&DV).sum(1)*10
meal=np.char.startswith(A.astype(str),'02')
P['meal']=meal.sum(1)*10;P['meal_alone']=(meal&S).sum(1)*10
P['allday_alone']=(~(aw&~S)).all(1)   # nunca acompañado despierto
P['with_anyone_out']=((aw&~S).sum(1)==0)
DW={'1':4/7,'2':1/7,'3':1/7,'4':1/7}
def wt(df):
    t=df.groupby('day').w.transform('sum');return df.w/t*df.day.map(DW)
def summ(df):
    w=wt(df)
    r={'n':len(df),'alone_h':(w*df.alone).sum()/60,'awake_h':(w*df.awake).sum()/60}
    r['pct']=100*r['alone_h']/r['awake_h']
    r['home_h']=(w*df.alone_home).sum()/60
    r['meal_pct']=100*(w*df.meal_alone).sum()/(w*df.meal).sum()
    r['nadie%']=100*(w*df.with_anyone_out).sum()
    return pd.Series(r).round(2)
B=P[P.EDAD>=10].copy()
B['edad']=pd.cut(B.EDAD,[9,14,19,24,34,44,54,64,74,84,130],labels=['10-14','15-19','20-24','25-34','35-44','45-54','55-64','65-74','75-84','85+'])
print('TOTAL');print(summ(B))
for g in ['SEXO','edad','TIPOHOG','IRELACTIV','INGRESOSH','TAMUN','ECIVIL','TIPO_ENTREV_DI','SALUD']:
    print('==',g);print(B.groupby(g,observed=True).apply(summ).to_string())
print('== sexo x edad');print(B.groupby(['edad','SEXO'],observed=True).apply(summ)[['n','alone_h','pct','nadie%']].unstack().round(1).to_string())
print('== mayores 65+ por hogar unipersonal y sexo')
M=B[B.EDAD>=65];print(M.groupby([M.TIPOHOG=='1','SEXO']).apply(summ).to_string())
#('/tmp/work/b24.pkl')
B.to_pickle('/tmp/work/b24.pkl')
print('== por dia (sin reponderar)')
for dd in '1234':
    x=B[B.day==dd];w=x.w/x.w.sum();print(dd,round((w*x.alone).sum()/60,2),round(100*(w*x.alone).sum()/(w*x.awake).sum(),1))
