import collections,random,json,pickle
import numpy as np
random.seed(1)
def ld02():
    mh={};hh=collections.defaultdict(list)
    for l in open('/tmp/dl0203/x/datos mh.txt',encoding='latin1'):
        a=int(l[29:32]); mh[l[:7]]=('h' if l[8]=='1' else 'm',a); hh[l[:5]].append(a)
    ch={}
    for l in open('/tmp/dl0203/x/datos ch.txt',encoding='latin1'):
        ch[l[:5]]=(l[87],l[15]=='1')
    ci={}
    for l in open('/tmp/dl0203/x/datos ci.txt',encoding='latin1'):
        ci[l[:7]]=(l[7]=='1' or l[8]=='1')
    mid={'1':350,'2':750,'3':1250,'4':1750,'5':2250,'6':2750,'7':4000,'8':6000}
    P={}
    for l in open('/tmp/dl0203/x/datos di.txt',encoding='latin1'):
        k=l[:7];d=l[9]
        seq=[l[10+13*i:13+13*i] for i in range(144)]
        w=float(l[1896:1907])/1e6*float(l[1907:1913])/1e5
        inc=ch.get(k[:5],('',False))
        P[k]=dict(day='1' if d in'1234' else {'5':'2','6':'3','7':'4'}[d],dd=d,w=w,sx=mh[k][0],age=mh[k][1],a=seq,off=12,
                  inc=mid.get(inc[0]),sd=inc[1],emp=ci.get(k,False),ages=hh[k[:5]])
    return P
def ld09():
    mh={};hh=collections.defaultdict(list)
    for l in open('/tmp/dl0910/x/MHOGAR.TXT',encoding='latin1'):
        a=int(l[14:17] or -1); mh[l[:7]]=('h' if l[7]=='1' else 'm',a); hh[l[:5]].append(a)
    dh={}
    for l in open('/tmp/dl0910/x/DHOGAR.TXT',encoding='latin1'):
        dh[l[:5]]=(l[17],l[18]=='1')
    ci={}
    for l in open('/tmp/dl0910/x/CINDIV.TXT',encoding='latin1'):
        ci[l[:7]]=(l[7]=='1' or l[8]=='1')
    mid={'1':900,'2':1600,'3':2500,'4':3800}
    P={}
    for l in open('/tmp/dl0910/x/DIARIO2.TXT',encoding='latin1'):
        k=l[:7]
        if k not in P:
            d=l[8];inc=dh.get(k[:5],('',False))
            P[k]=dict(day='1' if d in'1234' else {'5':'2','6':'3','7':'4'}[d],dd=d,w=float(l[28:44])/1e10,sx=mh[k][0],age=mh[k][1],a=['']*144,off=12,
                      inc=mid.get(inc[0]),sd=inc[1],emp=ci.get(k,False),ages=hh[k[:5]])
        P[k]['a'][int(l[9:12])-1]=l[12:15]
    return P
def quint(P):
    L=[]
    for k,p in P.items():
        if p['inc'] is None: p['q']=None;continue
        ag=sorted(p['ages'],reverse=True)
        cu=1+sum(0.5 if a>=14 else 0.3 for a in ag[1:])
        p['eq']=p['inc']/cu; L.append((p['eq']+random.random()*1e-3,p['w'],k))
    L.sort(); tot=sum(x[1] for x in L); c=0
    for eq,w,k in L:
        P[k]['q']=min(5,int((c+w/2)/tot*5)+1); c+=w
for name,f in [('2002',ld02),('2009',ld09)]:
    P=f(); quint(P)
    print(name,len(P),collections.Counter(p['q'] for p in P.values()), collections.Counter(p['dd'] for p in P.values()))
    pickle.dump(P,open(f'/tmp/an/P{name}.pkl','wb'))
P=pickle.load(open('/tmp/an/P2002.pkl','rb'))
c=collections.Counter(x[:3] for p in P.values() for x in p['a'])
print(sorted([(k,v) for k,v in c.items() if k[:1] in '68'])[:60])
