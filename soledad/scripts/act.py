import numpy as np,pandas as pd
exec(open('chart.py').read().split('z=np.load')[0])
z=np.load('/tmp/work/a24.npz',allow_pickle=True);B=pd.read_pickle('/tmp/work/b24.pkl')
A=z['A'].astype('U3');S=z['S'];aw=A!='011';al=aw&S
C={'trabajo':lambda a:np.char.startswith(a,'1'),'estudio':lambda a:np.char.startswith(a,'2'),'comer':lambda a:np.char.startswith(a,'02'),'tv':lambda a:np.isin(a,['821','822']),'ordenador/juegos':lambda a:np.char.startswith(a,'7'),'hogar':lambda a:np.isin(np.char.ljust(a,3).astype('U2'),['31','32','33','34','35','37'])}
for lo,hi in [(25,35),(15,25),(10,130)]:
    m9=(age9>=lo)&(age9<hi);m4=(B.EDAD.values>=lo)&(B.EDAD.values<hi)
    q9=wts(day[m9],w9[m9]);q4=wts(B.day.values[m4],B.w.values[m4])
    print(lo,hi,{k:(round(float(q9@(al9[m9]&f(A9[m9])).sum(1))*10),round(float(q4@(al[m4]&f(A[m4])).sum(1))*10)) for k,f in C.items()})
