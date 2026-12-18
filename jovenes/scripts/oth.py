import pickle,numpy as np
exec(open('/tmp/jov/an.py').read().split("R={}")[0])
E=pickle.load(open('/tmp/work/E.pkl','rb'))
for y,e in E.items():
    m=(e['age']>=15)&(e['age']<=29);q=wts(e['day'][m],e['w'][m]);A=e['A'][m]
    codes=[c for c in np.unique(A) if c[0]=='6' and c not in ('611','615','621','622','629','631')]
    print(y,codes,round(100*float(q@isin(A,codes).any(1)),1))
