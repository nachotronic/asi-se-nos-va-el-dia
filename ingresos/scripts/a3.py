import pandas as pd, numpy as np
D='/tmp/eet/raw/x/CSV/'
P=pd.read_pickle('/tmp/an/P2.pkl'); P=P[P.INGRESOSH!='9']
print(P.HORAHAB.dropna().sample(10,random_state=1).tolist())
d2=pd.read_csv(D+'EETdiario2_2425.tab',sep='\t',dtype=str,usecols=['IDHOGAR','NPERS','INTERVALO','APRIN'])
a=pd.to_numeric(d2.APRIN,errors='coerce').fillna(-1).astype(int)
d2['work']=((a>=111)&(a<=112)).astype(int); d2['sleep']=(a==11).astype(int); d2['i']=d2.INTERVALO.astype(int)
key=['IDHOGAR','NPERS']
W=d2.pivot_table(index=key,columns='i',values='work').reindex(columns=range(1,145))
S=d2.pivot_table(index=key,columns='i',values='sleep').reindex(columns=range(1,145))
P=P.set_index(key)
A=P[(P.EDAD>=25)&(P.EDAD<=64)&((P.TRABAJO=='1'))]
# wake time: first non-sleep interval after 04:00 following sleep -> approx: first interval >=1 where sleep==0 and from interval 7 (05:00)
Ss=S.loc[A.index].values
wake=[]
for row in Ss:
    # first awake slot after the first sleep block starting at slot 0
    j=np.argmax(row==0); wake.append(4*60+j*10)
A=A.assign(wake=wake)
Ws=W.loc[A.index]
A=A.assign(work_any=(A.trabajo>0), night=(Ws[list(range(1,19))+list(range(121,145))].sum(axis=1)>0))  # 04-07 or 24-04... adjust
# work at evening 20:00-24:00 slots: 20:00 = (20-4)*6+1=97..120
A=A.assign(evening=(Ws[list(range(97,121))].sum(axis=1)>0), early=(Ws[list(range(1,19))].sum(axis=1)>0))
we=A.DDIASEM.isin(['3','4'])
def f(g):
    wd=g[~g.DDIASEM.isin(['3','4'])]; wk=g[g.DDIASEM.isin(['3','4'])]
    av=lambda s,c: np.average(s[c],weights=s.w)
    return pd.Series({'despertar_laborable_min':av(wd[wd.wake<14*60],'wake'),
      'pct_trabaja_finde':av(wk,'work_any')*100,
      'pct_trabaja_tarde20_24_laborable':av(wd[wd.work_any],'evening')*100,
      'pct_trabaja_antes7_laborable':av(wd[wd.work_any],'early')*100,
      'trabajo_laborable':av(wd,'trabajo'),'trabajo_finde':av(wk,'trabajo')})
r=A.groupby('INGRESOSH').apply(f).T
print(r.round(1).to_string())
# hourly share working on weekdays per quintile (every hour)
wd=A[~A.DDIASEM.isin(['3','4'])]
out={}
for q,g in wd.groupby('INGRESOSH'):
    m=np.average(W.loc[g.index].values,axis=0,weights=g.w)*100
    out[q]=[round(m[h*6:(h+1)*6].mean(),1) for h in range(24)]
print(pd.DataFrame(out,index=[f'{(4+h)%24:02d}h' for h in range(24)]).to_string())
import json
res={}
for lab,sub in [('lab',A[~A.DDIASEM.isin(['3','4'])]),('fin',A[A.DDIASEM.isin(['3','4'])])]:
    res[lab]={}
    for q,g in sub.groupby('INGRESOSH'):
        m=np.average(W.loc[g.index].values,axis=0,weights=g.w)*100
        res[lab][q]=[round(m[i*3:(i+1)*3].mean(),1) for i in range(48)]  # 30-min from 04:00
json.dump(res,open('/tmp/an/hourly.json','w'))
print(res['fin']['1'][::2]);print(res['fin']['5'][::2])
