S02={'1': 0.123, '2': 0.123, '3': 0.129, '4': 0.126, '5': 0.167}
S09={'1': 0.065, '2': 0.062, '3': 0.061, '4': 0.062, '5': 0.25}
import pandas as pd, numpy as np, json, collections
R=[]
# 2002
mh={}
for l in open('/tmp/old/datos_emptiem0203/datos mh.txt',encoding='latin1'): mh[l[:7]]=l[8]
for l in open('/tmp/old/datos_emptiem0203/datos di.txt',encoding='latin1'):
    k=l[:7];d=l[9]
    if d not in '12345': continue
    w=float(l[1896:1907])/1e6*float(l[1907:1913])/1e5*(1/7)/S02[l[9]]
    wk=wh=co=0
    for i in range(144):
        b=l[10+13*i:23+13*i];a=b[:3];lug=b[11:13]
        if a[:2]=='11': wk+=1; wh+=(lug=='12')
        if a[:2]=='91': co+=1
    R.append(('2002-03',mh.get(k,'?'),w,wk*10,wh*10,co*10))
# 2009
mh={}
for l in open('/tmp/old/datos_emptiem0910/MHOGAR.TXT',encoding='latin1'): mh[l[:7]]=l[7]
P={}
for l in open('/tmp/old/datos_emptiem0910/DIARIO2.TXT',encoding='latin1'):
    k=l[:7];d=l[8]
    if d not in '12345': continue
    p=P.setdefault(k,[float(l[28:44])/1e10*(1/7)/S09[l[8]],0,0,0])
    a=l[12:15];lug=l[20:22]
    if a[:2]=='11': p[1]+=1;p[2]+=(lug=='11')
    if a[:2]=='91': p[3]+=1
for k,p in P.items(): R.append(('2009-10',mh.get(k,'?'),p[0],p[1]*10,p[2]*10,p[3]*10))
# 2024
d2=pd.read_parquet('/tmp/eet/x/md_EETdiario2_2425.parquet',columns=['IDHOGAR','NPERS','DDIASEM','APRIN','LUGAR','FACTORF'])
d2=d2[d2.DDIASEM.isin(['1','2'])].copy();d2['FACTORF']=d2.FACTORF*d2.DDIASEM.map({'1':4/7/.25,'2':1/7/.25})
d2['wk']=d2.APRIN.str[:2]=='11';d2['wh']=d2.wk&(d2.LUGAR=='10');d2['co']=d2.APRIN.str[:2]=='91'
g=d2.groupby(['IDHOGAR','NPERS']).agg(w=('FACTORF','first'),wk=('wk','sum'),wh=('wh','sum'),co=('co','sum')).reset_index()
mh=pd.read_parquet('/tmp/eet/x/md_EETmhogar_2425.parquet',columns=['IDHOGAR','NPERS','SEXO'])
g=g.merge(mh,on=['IDHOGAR','NPERS'],how='left')
for r in g.itertuples(): R.append(('2024-25','1' if r.SEXO=='1' else '6',r.w,r.wk*10,r.wh*10,r.co*10))
D=pd.DataFrame(R,columns=['ed','sx','w','wk','wh','co'])
D=D[D.wk>=240]
D['casa']=D.wh/D.wk>=0.8
out={}
for ed,x in D.groupby('ed'):
    o={'n':len(x),'casa%':100*(x.w*x.casa).sum()/x.w.sum(),'min_casa%':100*(x.w*x.wh).sum()/(x.w*x.wk).sum(),'commute':np.average(x.co,weights=x.w),'commute_fuera':np.average(x[~x.casa].co,weights=x[~x.casa].w),'work':np.average(x.wk,weights=x.w)}
    for s in ['1','6']:
        y=x[x.sx==s]; o['casa%_'+s]=100*(y.w*y.casa).sum()/y.w.sum()
    out[ed]=o
print(pd.DataFrame(out).round(1))
json.dump(out,open('/tmp/tt/hist_tt.json','w'))
