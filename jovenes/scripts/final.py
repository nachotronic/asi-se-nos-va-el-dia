import pickle,numpy as np,json
exec(open('/tmp/jov/an.py').read().split("R={}")[0])
E=pickle.load(open('/tmp/work/E.pkl','rb'))
HOME={'2024':['10'],'2009':['11'],'2002':['12']}
D=json.load(open('/tmp/work/D.json'));R=json.load(open('/tmp/work/R.json'))
out={'night':{},'gym':{},'ages':{},'R':R}
for y in D['night']:
    out['night'][y]=[[r[0],r[1],r[2],r[4],round(r[3]+r[5],2)] for r in D['night'][y]]
    g=np.array(D['gym'][y]);h=g.reshape(24,6).mean(1)  # from 4:00
    out['gym'][y]=np.round(h,2).tolist()
    e=E[y];A=e['A']
    for lo,hi in ((15,19),(20,24),(25,29)):
        m=(e['age']>=lo)&(e['age']<=hi)&np.isin(e['day'],['2','3']);q=wts(e['day'][m],e['w'][m],['2','3'])
        aw=A[m]!='011';o=aw&~np.isin(e['L'][m],HOME[y]+SECOND[y]+['  ',''])
        out['ages'].setdefault(f'{lo}-{hi}',{})[y]=round(100*float(q@o[:,126]),1)
    print(y,'gym by hour from 4:00',out['gym'][y])
print(out['ages'])
json.dump(out,open('/tmp/work/page.json','w'),separators=(',',':'))
