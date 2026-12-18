S02={'1': 0.123, '2': 0.123, '3': 0.129, '4': 0.126, '5': 0.167}
S09={'1': 0.065, '2': 0.062, '3': 0.061, '4': 0.062, '5': 0.25}
import pandas as pd, numpy as np, json
# returns per edition: arrays (144, clock from 04:00) share of workers (weekday, >=4h work) working at home, commuting
def acc(rows):
    # rows: list of (w, home[144] bool, comm[144] bool) aligned at 04:00
    W=sum(r[0] for r in rows)
    h=np.zeros(144);c=np.zeros(144)
    for w,hh,cc in rows: h+=w*hh;c+=w*cc
    return (h/W*100).round(2).tolist(),(c/W*100).round(2).tolist(),len(rows)
out={}
def shift(arr,off):  # arr indexed from start hour (06:00 -> off=12 slots after 04:00)
    a=np.zeros(144,bool)
    for i,v in enumerate(arr): a[(i+off)%144]=v
    return a
rows=[]
for l in open('/tmp/old/datos_emptiem0203/datos di.txt',encoding='latin1'):
    if l[9] not in '12345': continue
    w=float(l[1896:1907])/1e6*float(l[1907:1913])/1e5*(1/7)/S02[l[9]]
    bl=[l[10+13*i:23+13*i] for i in range(144)]
    wk=[b[:2]=='11' for b in bl]
    if sum(wk)<24: continue
    rows.append((w,shift([b[:2]=='11' and b[11:13]=='12' for b in bl],12),shift([b[:2]=='91' for b in bl],12)))
out['2002-03']=acc(rows)
P={}
for l in open('/tmp/old/datos_emptiem0910/DIARIO2.TXT',encoding='latin1'):
    if l[8] not in '12345': continue
    k=l[:7];p=P.setdefault(k,[float(l[28:44])/1e10*(1/7)/S09[l[8]],['']*144,['']*144])
    i=int(l[9:12])-1;p[1][i]=l[12:15];p[2][i]=l[20:22]
rows=[]
for w,a,lg in P.values():
    if sum(x[:2]=='11' for x in a)<24: continue
    rows.append((w,shift([a[i][:2]=='11' and lg[i]=='11' for i in range(144)],12),shift([a[i][:2]=='91' for i in range(144)],12)))
out['2009-10']=acc(rows)
d2=pd.read_parquet('/tmp/eet/x/md_EETdiario2_2425.parquet',columns=['IDHOGAR','NPERS','DDIASEM','INTERVALO','APRIN','LUGAR','FACTORF'])
d2=d2[d2.DDIASEM.isin(['1','2'])].copy();d2['FACTORF']=d2.FACTORF*d2.DDIASEM.map({'1':4/7/.25,'2':1/7/.25}).copy()
d2['wk']=d2.APRIN.str[:2]=='11'
n=d2.groupby(['IDHOGAR','NPERS']).wk.transform('sum')
d2=d2[n>=24]
d2['h']=d2.wk&(d2.LUGAR=='10');d2['c']=d2.APRIN.str[:2]=='91';d2['s']=d2.INTERVALO.astype(int)-1
tw=d2.groupby(['IDHOGAR','NPERS']).FACTORF.first().sum()
h=(d2[d2.h].groupby('s').FACTORF.sum().reindex(range(144)).fillna(0)/tw*100).round(2).tolist()
c=(d2[d2.c].groupby('s').FACTORF.sum().reindex(range(144)).fillna(0)/tw*100).round(2).tolist()
out['2024-25']=(h,c,int(d2.groupby(['IDHOGAR','NPERS']).ngroups))
json.dump(out,open('/tmp/tt/hist_hour.json','w'),separators=(',',':'))
for e,(h,c,n) in out.items():
    print(e,n,'max home',max(h),'at',4+h.index(max(h))/6,'| 11:00 home',h[42],'| commute peak',max(c),'at',4+c.index(max(c))/6, 'c 8:00',c[24],'c 18:00',c[84])
