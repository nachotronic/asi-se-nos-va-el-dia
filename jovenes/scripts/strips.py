import pickle,numpy as np,json
exec(open('/tmp/jov/an.py').read().split("R={}")[0])
E=pickle.load(open('/tmp/work/E.pkl','rb'))
HOME={'2024':['10'],'2009':['11'],'2002':['12']}
P=json.load(open('/tmp/work/page.json'))
def cat(y,a,l):
    if a=='011': return 0
    if l in HOME[y]: return 1 if a in SCR[y] else 2
    if l==BAR[y]: return 3
    if a[0]=='6' and a!='611': return 5
    return 4
S={}
for y,k in (('2009','0219004'),('2024','0540703')):
    e=E[y];i=list(e['key']).index(k)
    A=e['A'][i];L=e['L'][i]
    if y=='2009':  # original order 6:00->6:00 : undo roll
        A=np.roll(A,-12);L=np.roll(L,-12);start=6*60
    else: start=4*60
    S[y]={'start':start,'c':[cat(y,a,l) for a,l in zip(A,L)]}
    print(y,''.join(map(str,S[y]['c'])))
P['strips']=S
json.dump(P,open('/tmp/work/page.json','w'),separators=(',',':'))
