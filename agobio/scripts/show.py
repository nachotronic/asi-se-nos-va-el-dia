import pandas as pd,json,sys
A=json.load(open('/tmp/dl/x/dr_EETdiario1_2425.json',encoding='utf-8-sig'))['codelists']['T_ACTIV']
P=pd.read_pickle('Pfull.pkl')
for h in sys.argv[1:]:
  for _,p in P[P.IDHOGAR==h].iterrows():
    if p.PARENTESCO not in('00','01'): continue
    print('==',h,p.SEXO,p.EDAD,'ESTRES',p.ESTRES,'ACTEST',A.get(p.ACTEST,p.ACTEST),'VAL',p.D_VALORDIA,'CANSAN',p.CANSAN,'CONCILIA',p.CONCILIA,'HORAS',p.HORAHAB,'ISCO',p.ISCO,'TELE',p.TELETRAB)
    prev=None;out=[]
    for i,c in enumerate(p.a):
      if c!=prev:
        t=(4*60+i*10)%1440; out.append(f"{t//60:02d}:{t%60:02d} {A.get(c,c)}")
        prev=c
    print('\n'.join(out))
