import numpy as np, pandas as pd, json, collections
def rows(fn): 
    for l in open(fn,encoding='latin1'): yield l.rstrip('\n')
# ---- 2002-03
mh={};kids=collections.defaultdict(lambda:99)
for l in rows('/tmp/dl0203/x/datos mh.txt'):
    k=l[:7];sx=l[8];age=int(l[29:32]);mh[k]=(sx,age)
    kids[l[:5]]=min(kids[l[:5]],age)
P02=[]
for l in rows('/tmp/dl0203/x/datos ci.txt'):
    k=l[:7]; w=float(l[476:487])/1e6*float(l[487:493])/1e5
    P02.append(dict(k=k,h=l[:5],sx=mh[k][0],age=mh[k][1],i36=l[453],i37=l[454],w=w))
P02=pd.DataFrame(P02)
D02=[]
for l in rows('/tmp/dl0203/x/datos di.txt'):
    k=l[:7]; w=float(l[1896:1907])/1e6*float(l[1907:1913])/1e5
    D02.append(dict(k=k,h=l[:5],sx=mh[k][0],age=mh[k][1],d4=l[1885],w=w,dd=l[9]))
D02=pd.DataFrame(D02)
print(P02.i37.value_counts().head(), P02.i36.value_counts().head(), D02.d4.value_counts().head())
# ---- 2009-10
mh9={};kids9=collections.defaultdict(lambda:99)
for l in rows('/tmp/dl0910/x/MHOGAR.TXT'):
    a=int(l[14:17]); mh9[l[:7]]=(l[7],a); kids9[l[:5]]=min(kids9[l[:5]],a)
D09=[]
for l in rows('/tmp/dl0910/x/DIARIO1.TXT'):
    k=l[:7]; D09.append(dict(k=k,h=l[:5],sx=mh9[k][0],age=mh9[k][1],d4=l[12],w=float(l[-16:])/1e10))
D09=pd.DataFrame(D09); print(D09.d4.value_counts())
for df,K in [(P02,kids),(D02,kids),(D09,kids9)]:
    df['kid10']=[K[h]<10 for h in df.h]
    df['sx']=df.sx.map({'1':'h','6':'m'})
pd.to_pickle((P02,D02,D09),'hist.pkl')
