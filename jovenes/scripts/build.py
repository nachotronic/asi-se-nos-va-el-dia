import pickle,numpy as np,json
exec(open('/tmp/jov/an.py').read().split("R={}")[0])
E=pickle.load(open('/tmp/work/E.pkl','rb'))
HOME={'2024':['10'],'2009':['11'],'2002':['12']}
OTH={'2024':['33'],'2009':['14'],'2002':['15']}
S0=84  # 18:00
D={'night':{},'gym':{},'sport':{},'stats':{}}
for y,e in E.items():
    m=(e['age']>=15)&(e['age']<=29)&np.isin(e['day'],['2','3']);q=wts(e['day'][m],e['w'][m],['2','3'])
    A=e['A'][m][:,S0:];L=e['L'][m][:,S0:]
    st=np.full(A.shape,5)
    home=np.isin(L,HOME[y]+SECOND[y])
    st[home]=2; st[home&isin(A,SCR[y])]=1
    st[np.isin(L,OTH[y])]=3; st[L==BAR[y]]=4
    st[A=='011']=0
    D['night'][y]=[[round(100*float(q@(st[:,t]==k)),2) for k in range(6)] for t in range(st.shape[1])]
    # gym hourly (all days) 15-29
    m2=(e['age']>=15)&(e['age']<=29);q2=wts(e['day'][m2],e['w'][m2])
    g=(e['A'][m2]=='615');D['gym'][y]=np.round(100*(q2@g),2).tolist()
json.dump(D,open('/tmp/work/D.json','w'))
for y in D['night']:
    for t in (0,18,30,36,42,48,54,59):
        m=(18*60+t*10)%1440;print(y,f"{m//60}:{m%60:02d}",D['night'][y][t])
