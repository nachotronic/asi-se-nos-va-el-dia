import pandas as pd, numpy as np, json
z=np.load('/tmp/work/a24.npz',allow_pickle=True);B=pd.read_pickle('/tmp/work/b24.pkl')
P=pd.read_pickle('/tmp/work/p24.pkl');idx=P.index[P.EDAD>=10]
A,S,DV,L=z['A'][idx].astype('U3'),z['S'][idx],z['DV'][idx],z['L'][idx].astype('U2')
aw=A!='011';al=aw&S
DW={'1':4/7,'2':1/7,'3':1/7,'4':1/7}
def W(m): x=B[m];t=x.groupby('day').w.transform('sum');return (x.w/t*x.day.map(DW)).values
def curve(m):
    w=W(m);a=aw[m.values];s=al[m.values]
    return (100*(w@s)/(w@a)), (100*(w@s)/w.sum()), (100*(w@a)/w.sum())
groups={'todos':B.EDAD>=10,'65+ solos':(B.EDAD>=65)&(B.TIPOHOG=='1'),'65+ acompañados':(B.EDAD>=65)&(B.TIPOHOG!='1'),
 '25-44':(B.EDAD>=25)&(B.EDAD<45),'15-24':(B.EDAD>=15)&(B.EDAD<25)}
out={}
for g,m in groups.items():
    pa,pt,pw=curve(m);out[g]={'alone_of_awake':pa.round(1).tolist(),'alone_of_all':pt.round(1).tolist()}
    hrs=[(4+i//6)%24 for i in range(144)]
    # hourly mean print
    s=pd.Series(pa).groupby(np.arange(144)//6).mean().round(0).astype(int).tolist()
    print(g.ljust(16),' '.join(f'{v:2d}' for v in s[2:]))
print(' '*16,' '.join(f'{(6+h)%24:2d}' for h in range(22)))
# peak/min for todos (awake share >20%)
pa,pt,pw=curve(groups['todos'])
ok=pw>30
for nm,arr in [('max',np.where(ok,pa,-1)),('min',np.where(ok,pa,999))]:
    i=arr.argmax() if nm=='max' else arr.argmin(); print(nm, f'{4+i//6}:{i%6}0', round(pa[i],1))
i=pt.argmax();print('max alone of all',f'{(4+i//6)%24}:{i%6}0',round(pt[i],1))
json.dump(out,open('/tmp/work/curves.json','w'))
# activities done alone (minutes/day) among todos
w=W(B.EDAD>=10)
cats={'pantallas':lambda a:np.isin(a.astype('U2'),['72','73','82']),'hogar':lambda a:np.isin(a.astype('U2'),['31','32','33','34','35','37']),
'trabajo':lambda a:a.astype('U1')=='1','comer':lambda a:a.astype('U2')=='02','aseo':lambda a:a.astype('U2')=='03','trayectos':lambda a:a.astype('U1')=='9','lectura':lambda a:a.astype('U2')=='81','estudio':lambda a:a.astype('U1')=='2','deporte':lambda a:a.astype('U1')=='6','compras':lambda a:a.astype('U2')=='36'}
tot=(w@al.sum(1))*10
print('min solo total',round(tot))
for c,f in cats.items(): print(c, round((w@(al&f(A)).sum(1))*10), '% de esa actividad solo', round(100*(w@(al&f(A)).sum(1))/(w@(aw&f(A)).sum(1))))
print('solo con dispositivo min',round((w@(al&DV).sum(1))*10), 'acompañado con disp', round((w@((aw&~S)&DV).sum(1))*10))
print('solo en casa',round((w@(al&(L=='10')).sum(1))*10))
