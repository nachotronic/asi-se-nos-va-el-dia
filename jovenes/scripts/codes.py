import pickle,numpy as np,collections
E=pickle.load(open('/tmp/work/E.pkl','rb'))
for y,e in E.items():
    m=(e['age']>=15)&(e['age']<30)
    A=e['A'][m].ravel()
    c=collections.Counter(A)
    print(y,m.sum(),sorted([(k,v) for k,v in c.items() if k[:1] in '5678'],key=lambda t:t[0]))
