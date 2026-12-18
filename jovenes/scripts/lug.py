import pickle,numpy as np,collections
E=pickle.load(open('/tmp/work/E.pkl','rb'))
for y in ('2009','2002'):
    e=E[y];A=e['A'].ravel();L=e['L'].ravel()
    for c,n in collections.Counter(L).most_common(30):
        top=collections.Counter(A[L==c]).most_common(5)
        print(y,repr(c),n,[(a,round(k/n*100)) for a,k in top])
