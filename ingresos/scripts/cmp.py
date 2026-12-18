import pickle,collections,csv,json
import numpy as np, pandas as pd
def ld24():
    Pp=pd.read_pickle('/tmp/an/P.pkl').set_index(['IDHOGAR','NPERS'])
    P={}
    for r in csv.DictReader(open('/tmp/eet/raw/x/CSV/EETdiario2_2425.tab',encoding='latin1'),delimiter='\t'):
        k=(r['IDHOGAR'],r['NPERS'])
        if k not in P:
            m=Pp.loc[k]
            q=m.INGRESOSH
            P[k]=dict(day=r['DDIASEM'],dd={'3':'6','4':'7'}.get(r['DDIASEM'],'1'),w=float(r['FACTORF']),sx='h' if m.SEXO=='1' else 'm',age=int(m.EDAD),
              a=['']*144,off=0,q=None if q=='9' else int(q),sd=m.HCON_REC=='1',emp=(m.TRABAJO=='1') or (m.TRAB_AUS=='1'))
        P[k]['a'][int(r['INTERVALO'])-1]=r['APRIN'].strip().zfill(3)
    return P
Y={'2002':pickle.load(open('/tmp/an/P2002.pkl','rb')),'2009':pickle.load(open('/tmp/an/P2009.pkl','rb')),'2024':ld24()}
DW={'1':4/7,'2':1/7,'3':1/7,'4':1/7}
def isw(c): return c[:2]=='11'
F={'tv':lambda c:c in('821','822'),'deporte':lambda c:'612'<=c<='619','nopag':lambda c:c[:1]=='3','trabajo':isw,'dormir':lambda c:c=='011'}
out={}
for y,P in Y.items():
    R={}
    ev0=(20-4)*6 if y=='2024' else (20-6)*6
    for q in [1,2,3,4,5]:
        S=[p for p in P.values() if p.get('q')==q and 25<=p['age']<=64]
        tw=collections.Counter()
        for p in S: tw[(p['day'])]+=p['w']
        def mean(f,sub=None):
            s=0;t=collections.Counter()
            ss=[p for p in S if (sub is None or sub(p))]
            for p in ss: t[p['day']]+=p['w']
            for p in ss: s+=p['w']/t[p['day']]*DW[p['day']]*sum(10 for c in p['a'] if c and f(c))
            return s
        r={k:mean(f) for k,f in F.items()}
        r['nopag_m']=mean(F['nopag'],lambda p:p['sx']=='m'); r['nopag_h']=mean(F['nopag'],lambda p:p['sx']=='h')
        E=[p for p in S if p['emp'] and p['dd'] in('6','7')]
        r['finde']=sum(p['w'] for p in E if any(isw(c) for c in p['a']))/sum(p['w'] for p in E)*100
        E2=[p for p in S if p['emp'] and p['dd'] not in('6','7') and any(isw(c) for c in p['a'])]
        r['tarde']=sum(p['w'] for p in E2 if any(isw(c) for c in p['a'][ev0:ev0+24]))/sum(p['w'] for p in E2)*100
        r['sd']=sum(p['w'] for p in S if p['sd'])/sum(p['w'] for p in S)*100
        r['emp']=sum(p['w'] for p in S if p['emp'])/sum(p['w'] for p in S)*100
        r['n']=len(S); r['nfinde']=len(E)
        R[q]={k:round(v,1) for k,v in r.items()}
    out[y]=R
    print(y);print(pd.DataFrame(R).to_string())
json.dump(out,open('/tmp/an/cmp.json','w'))
