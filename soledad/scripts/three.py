import numpy as np, pandas as pd, json
DW={'1':4/7,'2':1/7,'3':1/7,'4':1/7}
def wts(day,w):
    out=np.zeros_like(w)
    for d,f in DW.items():
        m=day==d;out[m]=w[m]/w[m].sum()*f
    return out
dmap=lambda d:'1' if d in '1234' else {'5':'2','6':'3','7':'4'}[d]
E={}
# 2002-03
nmh={l[:5]:int(l[11:13]) for l in open('/tmp/dl0203/x/datos ch.txt',encoding='latin1')}
mh={l[:7]:(l[8],int(l[29:32])) for l in open('/tmp/dl0203/x/datos mh.txt',encoding='latin1')}
K=[];A=[];S=[];H=[];O=[];day=[];w=[]
for l in open('/tmp/dl0203/x/datos di.txt',encoding='latin1'):
    k=l[:7];K.append(k);day.append(dmap(l[9]));w.append(float(l[1896:1907])/1e6*float(l[1907:1913])/1e5)
    bl=[l[10+13*j:23+13*j] for j in range(144)]
    A.append([b[:3] for b in bl]);S.append([b[6]=='1' for b in bl]);H.append([b[7]=='1' or b[8]=='1' for b in bl]);O.append([b[9]=='1' for b in bl])
A=np.roll(np.array(A),12,1);S=np.roll(np.array(S),12,1);H=np.roll(np.array(H),12,1);O=np.roll(np.array(O),12,1)
rec=S|H|O
E['2002']=dict(A=A,S=S,H=H,O=O,rec=rec,day=np.array(day),w=np.array(w),age=np.array([mh[k][1] for k in K]),sex=np.array([mh[k][0] for k in K]),solo=np.array([nmh[k[:5]]==1 for k in K]))
# 2009-10
rows={}
for l in open('/tmp/dl0910/x/DIARIO2.TXT',encoding='latin1'):
    k=l[:7]
    if k not in rows: rows[k]=[l[8],float(l[28:44])/1e10,['']*144,['']*144]
    i=int(l[9:12])-1; rows[k][2][i]=l[12:15]; rows[k][3][i]=l[22:28]
mh9={l[:7]:(l[7],int(l[14:17])) for l in open('/tmp/dl0910/x/MHOGAR.TXT',encoding='latin1')}
nmh9={l[:5]:int(l[9:11]) for l in open('/tmp/dl0910/x/DHOGAR.TXT',encoding='latin1')}
K=list(rows);A=np.roll(np.array([rows[k][2] for k in K]),12,1);Wh=np.roll(np.array([[x.ljust(6) for x in rows[k][3]] for k in K]),12,1)
c=lambda i:np.vectorize(lambda s:s[i]=='1')(Wh)
S=c(0);H=c(1)|c(2)|c(3)|c(4);O=c(5)
E['2009']=dict(A=A,S=S,H=H,O=O,rec=S|H|O,day=np.array([dmap(rows[k][0]) for k in K]),w=np.array([rows[k][1] for k in K]),age=np.array([mh9[k][1] for k in K]),sex=np.array([mh9[k][0] for k in K]),solo=np.array([nmh9[k[:5]]==1 for k in K]))
# 2024
z=np.load('/tmp/work/a24.npz',allow_pickle=True);B=pd.read_pickle('/tmp/work/b24.pkl')
S=z['S'];H=z['D_PAREJA']|z['D_PADRES']|z['D_MENOR18']|z['D_OTRADUL'];O=z['D_OTROS']|z['D_FLIAOTRHOG']
E['2024']=dict(A=z['A'].astype('U3'),S=S,H=H,O=O,rec=S|H|O,day=B.day.values,w=B.w.values.astype(float),age=B.EDAD.values,sex=B.SEXO.values,solo=(B.NMH=='1').values)
out={'ages':[],'hours':{},'stack':{},'meals':{},'tot':{},'sol65':{},'grp':{}}
bins=[(10,25),(25,45),(45,65),(65,130)]
for y,e in E.items():
    A=e['A'];aw=(A!='011')&(A!='');nw=aw&~np.char.startswith(A,'1')&e['rec']
    for k in ('S','H','O'): e[k]=e[k]&nw
    e['H']=e['H']&~e['O']
    q=wts(e['day'],e['w']); m10=e['age']>=10
    def share(m): qq=wts(e['day'][m],e['w'][m]); return round(100*float(qq@e['S'][m].sum(1))/float(qq@nw[m].sum(1)),1)
    out['tot'][y]=share(m10)
    out['grp'][y]={f'{lo}-{hi-1}' if hi<130 else '65+':share(m10&(e['age']>=lo)&(e['age']<hi)) for lo,hi in bins}
    out['grp'][y]['Viven solos']=share(m10&e['solo'])
    out['grp'][y]['No viven solos']=share(m10&~e['solo'])
    meal=np.char.startswith(A,'02')&nw
    qq=wts(e['day'][m10],e['w'][m10])
    out['meals'][y]=round(100*float(qq@(meal&e['S'])[m10].sum(1))/float(qq@meal[m10].sum(1)),1)
    ms=m10&e['solo'];qs=wts(e['day'][ms],e['w'][ms]);out['meals'][y+'s']=round(100*float(qs@(meal&e['S'])[ms].sum(1))/float(qs@meal[ms].sum(1)),1)
    den=qq@nw[m10]
    out['stack'][y]={k:np.round(100*(qq@e[k][m10]  )/np.maximum(den,1e-9),1).tolist() for k in ('S','H','O')}
    out['hours'][y]=out['stack'][y]['S']
    print(y,'tot',out['tot'][y],out['grp'][y],'meals',out['meals'][y],out['meals'][y+'s'])
json.dump(out,open('/tmp/work/three.json','w'))
h=lambda x:pd.Series(x).groupby(np.arange(144)//6).mean().round().astype(int).tolist()
for y in E: print(y,h(out['hours'][y])[2:])
