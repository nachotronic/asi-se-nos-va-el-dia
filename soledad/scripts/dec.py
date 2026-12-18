import pandas as pd, numpy as np, pickle
exec(open('an.py').read().split('res={}')[0])
T={}
for y in ['24','09']:
    P,S=pickle.load(open(f'y{y}.pkl','rb'))
    A=np.asarray(S['A'],dtype='U3');awake=np.asarray(A,dtype='U2')!='01'
    pc=np.char.startswith(A,'03')
    P['solo']=(S['solo']&awake).sum(1)*10; P['solo_sin_aseo']=(S['solo']&awake&~pc).sum(1)*10
    P['cell']=pd.cut(P.EDAD,[9,19,29,44,64,79,120]).astype(str)+(P.NMH==1).map({True:'_solo',False:'_acomp'})
    P['ww']=W(P,np.ones(len(P),bool))
    T[y]=P
    print(y,'solo',round(wavg(P.solo,P.ww)),'solo sin aseo',round(wavg(P.solo_sin_aseo,P.ww)))
g={y:T[y].groupby('cell').apply(lambda d:pd.Series({'share':d.ww.sum(),'m':wavg(d.solo,d.ww)})) for y in T}
df=pd.concat(g,axis=1).round(3);print(df)
c24,c09=g['24'],g['09']
print('2024 real',(c24.share*c24.m).sum(),' 2024 con composición 2009',(c09.share*c24.m).sum(),' 2009',(c09.share*c09.m).sum())
