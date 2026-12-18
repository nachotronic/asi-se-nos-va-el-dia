import pandas as pd, numpy as np
D='/tmp/eet/x/'
def rp(n): return pd.read_parquet(D+f'md_EET{n}_2425.parquet')
d2=rp('diario2')
def cat(a):
    a=int(a) if a and a.strip() else -1
    if a==11: return 'dormir'
    if a==21: return 'comer'
    if 12<=a<=39: return 'aseo'
    if 111<=a<=112 or a==129: return 'trabajo'
    if 100<=a<200: return 'trabajo_otro'
    if 200<=a<300: return 'estudios'
    if 360<=a<370: return 'compras'
    if 380<=a<400 or 421<=a<=429: return 'cuidados'
    if 300<=a<400: return 'hogar'
    if 400<=a<520: return 'social'
    if 600<=a<700: return 'deporte'
    if 720<=a<740 or 820<=a<830: return 'pantallas'
    if 500<=a<900: return 'ocio'
    if a==910: return 'tray_trabajo'
    if 900<=a<1000: return 'tray_otros'
    return 'nc'
m={c:cat(c) for c in d2.APRIN.unique()}
d2['cat']=d2.APRIN.map(m)
d2['slot']=d2.INTERVALO.astype(int)-1
d2['casa']=d2.LUGAR=='10'
k=['IDHOGAR','NPERS']
g=d2.groupby(k)
P=pd.crosstab([d2.IDHOGAR,d2.NPERS],d2.cat)*10
P.columns=['m_'+c for c in P.columns]
w=d2.cat=='trabajo'
P['m_trab_casa']=(d2[w&d2.casa].groupby(k).size()*10).reindex(P.index).fillna(0)
P['m_trab_fuera']=P['m_trabajo']-P['m_trab_casa']
P['m_casa']=(d2[d2.casa].groupby(k).size()*10).reindex(P.index).fillna(0)
awake=d2.cat!='dormir'
for v,n in [('D_SOLO','solo'),('D_PAREJA','pareja'),('D_MENOR18','menores'),('D_OTROS','amigos'),('DISPO','dispo')]:
    P['m_'+n]=(d2[awake&(d2[v]=='1')].groupby(k).size()*10).reindex(P.index).fillna(0)
# wake time: first non-sleep slot from slot 12 (06:00 = 04:00+2h -> slot 12)... use first awake slot after 04:00 among slots 0..
sl=d2[awake].groupby(k).slot
# first awake slot after a sleep block in morning: first awake slot >= the last sleep slot before 12:00
s_m=d2[(d2.cat=='dormir')&(d2.slot<48)].groupby(k).slot.max()  # last sleep slot before 12:00
P['despertar']=(s_m.reindex(P.index)+1)*10/60+4
ws=d2[w].groupby(k).slot
P['trab_ini']=ws.min()*10/60+4; P['trab_fin']=(ws.max()+1)*10/60+4
# bedtime: first sleep slot after 18:00 (slot 84)
P['acostarse']=d2[(d2.cat=='dormir')&(d2.slot>=84)].groupby(k).slot.min()*10/60+4
f=g[['DDIASEM','FACTORF','TRIM']].first()
P=P.join(f)
P.to_parquet('/tmp/tt/person.parquet')
print(P.shape); print(P.describe().T[['mean']])
