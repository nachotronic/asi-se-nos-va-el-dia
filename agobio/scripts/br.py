exec(open('load.py').read())
P=P[P.ESTRES.notna()].copy()
def wm(df,c='agob'):
  x=df[df[c].notna()]; return f"{(x[c]*x.w).sum()/x.w.sum()*100:5.1f} (n={len(x)})"
def by(name,s):
  print('--',name)
  for g,df in P.groupby(s,dropna=False): print(' ',g,wm(df))
P['sx']=P.SEXO.map({'1':'h','6':'m'})
P['edad']=pd.cut(P.EDAD,[14,24,34,44,54,64,74,200],labels=['15-24','25-34','35-44','45-54','55-64','65-74','75+'])
by('sexo',P.sx); by('edad',P.edad); by('edad x sexo',[P.edad,P.sx])
P['kidcat']=np.select([P.nkids==0,P.minkid<3,P.minkid<6,P.minkid<12],['sin','0-2','3-5','6-11'],'12-17')
by('hijos (menor)',P.kidcat); by('nhijos',P.nkids.clip(0,3))
by('kids x sexo',[P.kidcat,P.sx])
by('relact',P.IRELACTIV); by('jornada (ocup)',P[P.IRELACTIV=='1'].JOR_COMP)
P['hrs']=pd.cut(P.HORAHAB/10,[0,30,39,41,50,200]); by('horas (HORAHAB/10?)',P.hrs)
by('ingresos',P.INGRESOSH); by('estudios',P.ESTUDIOS); by('tipohog',P.TIPOHOG)
by('teletrab',P[P.IRELACTIV=='1'].TELETRAB); by('empresario',P[P.IRELACTIV=='1'].EMPRESARIO)
by('concilia',P.CONCILIA); by('salud',P.SALUD); by('ccaa',P.CCAA); by('tamun',P.TAMUN)
by('ayuda domestica pagada',P.HCON_REC); by('isco1',P[P.IRELACTIV=='1'].ISCO.str[:1])
