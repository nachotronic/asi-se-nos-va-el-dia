import pandas as pd, numpy as np, json
DW={'1':4/7,'2':1/7,'3':1/7,'4':1/7}
def wts(day,w):
    day=np.asarray(day);w=np.asarray(w,float);out=np.zeros_like(w)
    for d,f in DW.items():
        m=day==d;out[m]=w[m]/w[m].sum()*f
    return out
# 2009 slot arrays
rows={}
for l in open('/tmp/dl0910/x/DIARIO2.TXT',encoding='latin1'):
    k=l[:7]
    if k not in rows: rows[k]=[l[8],float(l[28:44])/1e10,['']*144,['']*144]
    i=int(l[9:12])-1; rows[k][2][i]=l[12:15]; rows[k][3][i]=l[22:28]
mh={l[:7]:(l[7],int(l[14:17])) for l in open('/tmp/dl0910/x/MHOGAR.TXT',encoding='latin1')}
nmh={l[:5]:int(l[9:11]) for l in open('/tmp/dl0910/x/DHOGAR.TXT',encoding='latin1')}
K=list(rows);day=np.array(['1' if rows[k][0] in '1234' else {'5':'2','6':'3','7':'4'}[rows[k][0]] for k in K])
w9=np.array([rows[k][1] for k in K]);age9=np.array([mh[k][1] for k in K]);solo9=np.array([nmh[k[:5]]==1 for k in K])
A9=np.array([rows[k][2] for k in K]);Wh=np.array([rows[k][3] for k in K])
# rotate 2009 (starts 06:00) to 04:00 start: slot j (06:00+) -> j+12
A9=np.roll(A9,12,axis=1);Wh=np.roll(Wh,12,axis=1)
aw9=(A9!='011')&(A9!='')&(np.char.str_len(Wh)==6)
al9=aw9&(np.char.startswith(Wh,'1'))
fr9=aw9&(np.char.find(Wh,'1',5)==5) # OTCON pos 6
z=np.load('/tmp/work/a24.npz',allow_pickle=True);B=pd.read_pickle('/tmp/work/b24.pkl')
A=z['A'].astype('U3');S=z['S'];aw=A!='011';al=aw&S;fr=aw&(z['D_OTROS']|z['D_FLIAOTRHOG'])
w4=wts(B.day.values,B.w.values)
def curve(w,a,s,m): w=w[m];return np.round(100*(w@s[m])/np.maximum(w@a[m],1e-9),1)
age4=B.EDAD.values;solo4=(B.NMH=='1').values
out={}
out['h24']=curve(w4,aw,al,age4>=10).tolist()
out['h09']=curve(w9,aw9,al9,age9>=10).tolist()
out['h24_65s']=curve(wts(B.day.values[(age4>=65)&solo4],B.w.values[(age4>=65)&solo4]),aw[(age4>=65)&solo4],al[(age4>=65)&solo4],np.ones(((age4>=65)&solo4).sum(),bool)).tolist()
m=(age4>=65)&~solo4
out['h24_65a']=curve(wts(B.day.values[m],B.w.values[m]),aw[m],al[m],np.ones(m.sum(),bool)).tolist()
# by age
bins=[(10,15),(15,20),(20,25),(25,30),(30,35),(35,45),(45,55),(55,65),(65,75),(75,85),(85,130)]
ages=[]
for lo,hi in bins:
    r={'g':f'{lo}-{hi-1}' if hi<130 else '85+'}
    for nm,ww,a,s,f,ag,dd in [('a24',B.w.values,aw,al,fr,age4,B.day.values),('a09',w9,aw9,al9,fr9,age9,day)]:
        m=(ag>=lo)&(ag<hi);q=wts(dd[m],ww[m]);r[nm]=round(float(q@s[m].sum(1))*10)
        r['f'+nm[1:]]=round(float(q@f[m].sum(1))*10)
    ages.append(r)
out['ages']=ages
for nm,ww,a,s,f,ag,dd in [('24',B.w.values,aw,al,fr,age4,B.day.values),('09',w9,aw9,al9,fr9,age9,day)]:
    m=ag>=10;q=wts(dd[m],ww[m]);print(nm,'solo',round(float(q@s[m].sum(1))*10),'amigos/fam fuera',round(float(q@f[m].sum(1))*10))
print(json.dumps(ages))
# heroine diary 4470
i=4470;who=np.where(~aw[i],'z',np.where(S[i],'s','c'))
out['diary']=''.join(who)
lab=json.load(open('/tmp/dl/x/dr_EETdiario2_2425.json'))['codelists']['T_ACTIV']
json.dump(out,open('/tmp/work/chart.json','w'))
h=lambda x:pd.Series(x).groupby(np.arange(144)//6).mean().round().astype(int).tolist()
print('09 hourly',h(out['h09']));print('24 hourly',h(out['h24']))
