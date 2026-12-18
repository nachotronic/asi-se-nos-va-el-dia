import pickle,numpy as np,json
E=pickle.load(open('/tmp/work/E.pkl','rb'))
DW={'1':4/7,'2':1/7,'3':1/7,'4':1/7}
def wts(day,w,days=None):
    out=np.zeros_like(w)
    ds={k:(v if days is None else 1/len(days)) for k,v in DW.items() if days is None or k in days}
    for d,f in ds.items():
        m=day==d
        if m.sum(): out[m]=w[m]/w[m].sum()*f
    return out/out.sum()
SECOND={'2024':['36','37'],'2009':['12','23'],'2002':['13','2 ']}
BAR={'2024':'34','2009':'21','2002':'16'}
def isin(A,codes): return np.isin(A,codes)
SCR={'2002':['820','821','822','722','723','724','725','733'],
     '2009':['821','822','829','721','722','723','729','733'],
     '2024':['821','822','823','721','722','729','733','734','735','515','516']}
TV={'2002':['820','821','822'],'2009':['821','822','829'],'2024':['821','822','823']}
CMP={'2002':['722','723','724','725','733'],'2009':['721','722','723','729','733'],'2024':['721','722','729','733','734','735','515','516']}
R={}
def grp(e,lo,hi,sex=None):
    m=(e['age']>=lo)&(e['age']<=hi)
    if sex: m&=e['sex']==sex
    return m
for y,e in E.items():
    A=e['A'];r={}
    for name,(lo,hi) in {'15-29':(15,29),'30-64':(30,64),'65+':(65,120),'15-19':(15,19),'20-24':(20,24),'25-29':(25,29)}.items():
        m=grp(e,lo,hi);q=wts(e['day'][m],e['w'][m]);Am=A[m]
        def mins(codes): return round(float(q@isin(Am,codes).sum(1))*10,1)
        def pct(codes): return round(float(q@(isin(Am,codes).any(1)))*100,1)
        sp=[c for c in np.unique(Am) if c[:2] in('61',) and c!='611']+(['617'] if y=='2002' else [])
        sport=[c for c in np.unique(Am) if c[0]=='6' and c not in ('611','621','631','622','629')]
        r[name]=dict(scr=mins(SCR[y]),tv=mins(TV[y]),cmp=mins(CMP[y]),gym=mins(['615']),gym_p=pct(['615']),sport=mins(sport),sport_p=pct(sport),walk=mins(['611']),walk_p=pct(['611']),sleep=mins(['011']),n=int(m.sum()))
        if y=='2024':
            aw=Am!='011'
            r[name]['dispo_aw']=round(float(q@(e['X'][m]&aw).sum(1))*10,1)
    R[y]=r
    for g in r: print(y,g,r[g])
json.dump(R,open('/tmp/work/R.json','w'))
