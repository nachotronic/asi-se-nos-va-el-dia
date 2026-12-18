import pickle,numpy as np,json,collections
exec(open('/tmp/jov/an.py').read().split("R={}")[0])
E=pickle.load(open('/tmp/work/E.pkl','rb'))
HOME={'2024':['10'],'2009':['11'],'2002':['12']}
OTH={'2024':['33'],'2009':['14'],'2002':['15']}
for y,e in E.items():
    A=e['A']
    for sx in ('h','m'):
        m=(e['age']>=15)&(e['age']<=29)&(e['sex']==sx);q=wts(e['day'][m],e['w'][m])
        g=float(q@(A[m]=='615').any(1))*100
        mm=m&np.isin(e['day'],['2','3']);qq=wts(e['day'][mm],e['w'][mm],['2','3'])
        aw=A[mm]!='011';outh=aw&~np.isin(e['L'][mm],HOME[y]+SECOND[y]+['  ',''])
        print(y,sx,'gym%',round(g,1),'out1:00 finde',round(100*float(qq@outh[:,126]),1),'sleep',round(float(q@(A[m]=='011').sum(1))*10))
    # what awake-at-home young do at 0:00-2:00 fri/sat
    m=(e['age']>=15)&(e['age']<=29)&np.isin(e['day'],['2','3']);q=wts(e['day'][m],e['w'][m],['2','3'])
    sl=slice(120,132);Am=A[m][:,sl];Lm=e['L'][m][:,sl]
    hm=(Am!='011')&np.isin(Lm,HOME[y])
    c=collections.Counter();tot=0
    for i in range(Am.shape[0]):
        for j in range(Am.shape[1]):
            if hm[i,j]: c[Am[i,j]]+=q[i];tot+=q[i]
    print(y,'casa despiertos 0-2h:',[(k,round(100*v/tot)) for k,v in c.most_common(8)], 'scr share',round(100*sum(v for k,v in c.items() if k in SCR[y])/tot))
    # out at 1:00 where
    Lm=e['L'][m][:,126];Am1=A[m][:,126];aw=Am1!='011'
    c=collections.Counter()
    for i in range(len(Lm)):
        if aw[i] and Lm[i] not in HOME[y]+SECOND[y]: c[Lm[i]]+=q[i]
    print(y,'fuera 1:00 lugar',[(k,round(100*v,1)) for k,v in c.most_common(8)])
    # age 15-29 living situation unknown; share students
