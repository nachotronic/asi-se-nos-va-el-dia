import pandas as pd, numpy as np, pickle, json
exec(open('an.py').read().split('res={}')[0])
for y in ['24','09']:
    P,S=pickle.load(open(f'y{y}.pkl','rb'))
    A=S['A'].astype('U3');awake=A.astype('U2')!='01'
    anyf=np.zeros_like(awake)
    for c in S:
        if c not in('A','start','dispo','lugar'): anyf|=S[c]
    w=W(P,np.ones(len(P),bool))
    blank=(awake&~anyf).sum(1)*10; both=(awake&S['solo']&(anyf&~S['solo'])).sum(1)*10
    print(y,'awake slots with no flag (min/day):',round(wavg(blank,w),1),' solo+otro a la vez:',round(wavg(both,w),1))
    P['living_alone']=P.NMH==1
    print(' % viviendo solo (10+):',round(100*wavg(P.living_alone,w),1),' % 65+',round(100*wavg(P.EDAD>=65,w),1))
    # within-group solo by living alone x ag3
    P['ag3']=pd.cut(P.EDAD,[9,29,64,120],labels=['10-29','30-64','65+'])
    P['solo_min']=(S['solo']&awake).sum(1)*10
    for la in [False,True]:
        for g in ['10-29','30-64','65+']:
            m=((P.living_alone==la)&(P.ag3==g)).values;ww=W(P,m)
            print('  vive solo' if la else '  acompañado',g,int(m.sum()),round(wavg(P.solo_min,ww)))
    # activities done alone, by activity group, min/day
    G={'pantallas (TV, vídeo)':['82'],'trabajo':['11','12','13','10'],'tareas hogar':['30','31','32','33','34','35','37'],'comer':['02'],'aseo':['03'],'compras':['36'],'trayectos':['9'],'internet/ordenador':['71','72'],'leer':['81'],'pasear/deporte':['61'],'radio/música':['83'],'ocio pasivo/descanso':['53'],'juegos':['73'],'estudios':['2']}
    solo=S['solo']&awake
    out={}
    for g,pre in G.items():
        mk=np.zeros_like(solo)
        for p in pre: mk|=np.char.startswith(np.asarray(A,dtype='U3'),p)
        out[g]=(round(wavg((solo&mk).sum(1)*10,w)),round(wavg((mk&awake).sum(1)*10,w)))
    print(' actividad: (min solo, min total)',out)
    if y=='24':
        ci=pd.read_pickle('cindiv.pkl');ci['k']=ci.IDHOGAR+ci.NPERS
        P=P.merge(ci[['k','TIPO_ENTREV_DI']],on='k',how='left')
        print(P.TIPO_ENTREV_DI.value_counts())
        for t,_ in P.groupby('TIPO_ENTREV_DI'):
            m=(P.TIPO_ENTREV_DI==t).values;ww=W(P,m)
            print(' modo',t,int(m.sum()),round(wavg(P.solo_min,ww)), 'edad media',round(wavg(P.EDAD,ww)))
