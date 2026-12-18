import pandas as pd,numpy as np,json
P=pd.read_pickle('Pfull.pkl'); P=P[P.ESTRES.notna()].copy()
P['w2']=P.w*P.day.map({'1':4/7,'2':1/7,'3':1/7,'4':1/7})/(P.groupby('day').w.transform('sum')/P.w.sum())
P['sx']=P.SEXO.map({'1':'h','6':'m'})
P['ag']=pd.cut(P.EDAD,[14,24,34,44,54,64,200],labels=['15','25','35','45','55','65']).astype(str)
P['ki']=np.select([P.minkid<6,P.minkid<18],['p','g'],'n')
P['tr']=np.where(P.IRELACTIV=='1','t','n')
cube={}
for (s,a,k,t),d in P.groupby(['sx','ag','ki','tr']):
  cube[s+a+k+t]=[round(float(np.average(d.agob,weights=d.w))*100,1),len(d),round(float(np.average(d.ESTRES==1,weights=d.w))*100,1)]
print(len(cube), sorted(cube.items(),key=lambda x:x[1][1])[:12])
O=json.load(open('agobio_small.json'))
O['cube']=cube
P['cb']=pd.cut(P.carga,[-1,120,240,360,480,600,720,2000],labels=['0-2','2-4','4-6','6-8','8-10','10-12','12+'])
O['carga']={s:[[str(b),round(float(np.average(dd.agob,weights=dd.w2))*100,1),len(dd)] for b,dd in d.groupby('cb',observed=True)] for s,d in P.groupby('sx')}
json.dump(O,open('agobio_small.json','w'),ensure_ascii=False,separators=(',',':'))
print(O['carga'])
