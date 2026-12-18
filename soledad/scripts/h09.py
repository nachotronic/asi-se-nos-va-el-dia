import numpy as np, pandas as pd, collections
mh={l[:7]:(l[7],int(l[14:17])) for l in open('/tmp/dl0910/x/MHOGAR.TXT',encoding='latin1')}
nmh={l[:5]:int(l[9:11]) for l in open('/tmp/dl0910/x/DHOGAR.TXT',encoding='latin1')}
P={}
for l in open('/tmp/dl0910/x/DIARIO2.TXT',encoding='latin1'):
    k=l[:7]
    if k not in P:
        d=l[8];P[k]=dict(day='1' if d in '1234' else {'5':'2','6':'3','7':'4'}[d],w=float(l[28:44])/1e10,sx=mh[k][0],age=mh[k][1],nmh=nmh[k[:5]],aw=0,al=0,rec=0,meal=0,mealal=0)
    p=P[k];a=l[12:15];ww=l[22:28]
    if a=='011' or a.strip()=='': continue
    p['aw']+=1
    if '1' in ww: p['rec']+=1
    if ww[0]=='1': p['al']+=1
    if a[:2]=='02':
        p['meal']+=1; p['mealal']+=ww[0]=='1'
D=pd.DataFrame(P.values())
print(len(D),'awake slots',D.aw.sum(),'recorded',D.rec.sum())
D.to_pickle('/tmp/work/p09.pkl')
B=pd.read_pickle('/tmp/work/b24.pkl');B['sx']=B.SEXO;B['age']=B.EDAD;B['nmh']=B.NMH.astype(int);B['aw']=B.awake/10;B['al']=B.alone/10;B['meal']=B.meal/10;B['mealal']=B.meal_alone/10
DW={'1':4/7,'2':1/7,'3':1/7,'4':1/7}
def s(df):
    t=df.groupby('day').w.transform('sum');w=df.w/t*df.day.map(DW)
    return pd.Series({'n':len(df),'h_solo':round((w*df.al).sum()/6,2),'pct':round(100*(w*df.al).sum()/(w*df.aw).sum(),1),'comidas%':round(100*(w*df.mealal).sum()/(w*df.meal).sum(),1)})
for nm,df in [('2009-10',D),('2024-25',B)]:
    df=df[df.age>=10].copy()
    df['g']=pd.cut(df.age,[9,24,44,64,130],labels=['10-24','25-44','45-64','65+'])
    print('###',nm);print(s(df).to_dict())
    print(df.groupby('g',observed=True).apply(s).to_string())
    print('vive solo',s(df[df.nmh==1]).to_dict(),' 65+ vive solo',s(df[(df.nmh==1)&(df.age>=65)]).to_dict())
    print('% personas 10+ que viven solas (pond.)',round(100*(df.w*(df.nmh==1)).sum()/df.w.sum(),1), ' 65+', round(100*(df.w*((df.nmh==1)&(df.age>=65))).sum()/(df.w*(df.age>=65)).sum(),1))
    print('mujeres',s(df[df.sx=='6']).to_dict(),'hombres',s(df[df.sx=='1']).to_dict())
