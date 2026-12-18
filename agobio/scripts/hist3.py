import pandas as pd,numpy as np,json
P02,_,_=pd.read_pickle('hist.pkl')
P02=P02[(P02.age>=15)&P02.i37.isin(['1','6'])].copy(); P02['v']=(P02.i37=='1').astype(float)
exec(open('load.py').read())
P=P[P.ESTRES.notna()].copy(); P['sx']=P.SEXO.map({'1':'h','6':'m'}); P['v']=P.agob; P['age']=P.EDAD
pc=lambda d: float(np.average(d.v,weights=d.w))*100
B=[15,25,35,45,55,65,200];L=['15-24','25-34','35-44','45-54','55-64','65+']
out={}
for yr,df in [('2002',P02),('2024',P)]:
  df['g']=pd.cut(df.age,B,right=False,labels=L)
  r=[]
  for g,d in df.groupby('g',observed=True):
    m=pc(d[d.sx=='m']);h=pc(d[d.sx=='h']); r.append([g,round(m,1),round(h,1),round(m/h,2)])
  r.append(['Total',round(pc(df[df.sx=='m']),1),round(pc(df[df.sx=='h']),1),round(pc(df[df.sx=='m'])/pc(df[df.sx=='h']),2)])
  out[yr]=r; print(yr,r)
O=json.load(open('agobio_small.json')); O['hist']=out
json.dump(O,open('agobio_small.json','w'),ensure_ascii=False,separators=(',',':'))
