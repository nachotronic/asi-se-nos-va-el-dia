import pandas as pd,numpy as np,json
P=pd.read_pickle('Pfull.pkl'); P=P[P.ESTRES.notna()].copy()
P['sx']=P.SEXO.map({'1':'h','6':'m'})
def pct(df,c='agob'): return round(float(np.average(df[c],weights=df.w))*100,1)
O={}
O['total']=pct(P); O['sexo']={s:pct(df) for s,df in P.groupby('sx')}
O['dist']={s:[round(float(df[df.ESTRES==v].w.sum()/df.w.sum()*100),1) for v in range(1,6)] for s,df in P.groupby('sx')}
O['dist']['t']=[round(float(P[P.ESTRES==v].w.sum()/P.w.sum()*100),1) for v in range(1,6)]
bins=[15,20,25,30,35,40,45,50,55,60,65,70,75,80,200]
P['eb']=pd.cut(P.EDAD,bins,right=False,labels=[f'{a}' for a in bins[:-1]])
O['edad']={s:[[int(e),pct(d),len(d)] for e,d in df.groupby('eb',observed=True)] for s,df in P.groupby('sx')}
P['kidcat']=np.select([P.nkids==0,P.minkid<3,P.minkid<6,P.minkid<12],['sin','0-2','3-5','6-11'],'12-17')
O['hijos']={s:{k:[pct(d),len(d)] for k,d in df.groupby('kidcat')} for s,df in P.groupby('sx')}
# ocupados con hijos<12 lun-jue
lab=P[P.day=='1']
def mins(df): 
  r={c:round(float(np.average(df[c],weights=df.w))) for c in ['carga','trabajo','ocio','dormir']}
  return r
T=pd.read_pickle('T.pkl'); lab=lab.merge(T[['hogar','compras','cuidados','trayectos','estudio']].rename(columns=lambda c:c+'_'),left_on='k',right_index=True)
lab['nopag']=lab.hogar_+lab.compras_+lab.cuidados_
pa=lab[(lab.IRELACTIV=='1')&(lab.minkid<12)]
O['padres']={s:{**mins(df),'nopag':round(float(np.average(df.nopag,weights=df.w))),'tray':round(float(np.average(df.trayectos_,weights=df.w))),'agob':pct(df),'n':len(df)} for s,df in pa.groupby('sx')}
sk=lab[(lab.IRELACTIV=='1')&(lab.nkids==0)&(lab.EDAD<45)]
O['sinhijos']={s:{**mins(df),'nopag':round(float(np.average(df.nopag,weights=df.w))),'agob':pct(df),'n':len(df)} for s,df in sk.groupby('sx')}
# carga bins
P['cb']=pd.cut(P.carga,[-1,120,240,360,480,600,720,2000],labels=['0-2','2-4','4-6','6-8','8-10','10-12','12+'])
O['carga']={s:[[str(b),pct(d),len(d)] for b,d in df.groupby('cb',observed=True)] for s,df in P.groupby('sx')}
# por nivel ESTRES minutos (todos días)
O['niveles']=[{**mins(df),'nivel':int(v)} for v,df in P.groupby('ESTRES')]
for c in ['CANSAN','INSOMN','PROCRAS']:
  P[c+'f']=P[c].isin([1,2]).astype(float); O[c]={int(g):pct(df,c+'f') for g,df in P.groupby('agob')}
O['estudios']={}
P['est']=pd.cut(P.ESTUDIOS.astype(int),[-1,1,2,4,5,9],labels=['Primaria o menos','ESO','Bachillerato','FP superior','Universidad'])
O['estudios']=[[str(k),pct(d),len(d)] for k,d in P.groupby('est',observed=True)]
O['ingresos']=[[k,pct(d),len(d)] for k,d in P[P.INGRESOSH!='9'].groupby('INGRESOSH')]
oc=P[P.IRELACTIV=='1'].copy(); oc['h']=oc.HORAHAB/10
oc['hb']=pd.cut(oc.h,[0,30,39.9,40.1,50,99],labels=['Menos de 30','30-39','40','41-50','Más de 50'])
O['horas']=[[str(k),pct(d),len(d)] for k,d in oc[oc.HORAHAB<990].groupby('hb',observed=True)]
O['concilia']=[[int(k),pct(d),len(d)] for k,d in P.groupby('CONCILIA')]
O['relact']={k:[pct(d),len(d)] for k,d in P.groupby('IRELACTIV')}
O['tele']={k:pct(d) for k,d in oc.groupby('TELETRAB')}
# estudios dentro de ocupados para teletrabajo control
O['tele_univ']={k:pct(d) for k,d in oc[oc.ESTUDIOS.astype(int)>=6].groupby('TELETRAB')}
# jóvenes
y=P[P.EDAD<25]; O['jovenes']={s:{**mins(df),'estudio':round(float(np.average(df.merge(T[['estudio']],left_on='k',right_index=True).estudio,weights=df.w))),'agob':pct(df)} for s,df in y.groupby('sx')}
O['estud_jov']={s:pct(d) for s,d in y[y.IRELACTIV=='3'].groupby('sx')}
# franjas: padres ocupados hijos<12 lun-jue
def g(c):
  if c=='011':return 'dormir'
  if c[0]=='1':return 'pag'
  if c[:2] in ('31','32','33','34','35','36','37','38','39') or c[:2]=='93' and False: return 'nopag'
  if c[0] in '5678':return 'ocio'
  return 'otro'
pa2=pa.copy()
sl={}
for s,df in pa2.groupby('sx'):
  W=df.w.values/df.w.sum(); M=np.array([[g(c) for c in a] for a in df.a])
  sl[s]={k:[round(float((W*(M[:,i]==k)).sum())*100,1) for i in range(144)] for k in ['pag','nopag','ocio','dormir']}
O['franjas']=sl
json.dump(O,open('agobio.json','w'),ensure_ascii=False)
import pprint; pprint.pprint({k:v for k,v in O.items() if k!='franjas'},width=200)
