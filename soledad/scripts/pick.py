import pandas as pd, numpy as np, json
z=np.load('/tmp/work/a24.npz',allow_pickle=True);P=pd.read_pickle('/tmp/work/p24.pkl');B=pd.read_pickle('/tmp/work/b24.pkl')
lab=json.load(open('/tmp/dl/x/dr_EETdiario2_2425.json'))['codelists']['T_ACTIV']
A=z['A'].astype('U3');S=z['S'];L=z['L'].astype('U2');DV=z['DV']
W={c:z[c] for c in ['D_PAREJA','D_PADRES','D_MENOR18','D_OTRADUL','D_FLIAOTRHOG','D_OTROS']}
cand=B[(B.SEXO=='6')&(B.EDAD.between(76,84))&(B.TIPOHOG=='1')&(B.day=='1')&(B.alone/B.awake>0.85)&(B.alone/B.awake<1)]
print(len(cand))
import random;random.seed(4)
for i in random.sample(list(cand.index),3):
    r=B.loc[i];print('\n###',i,r.EDAD,r.ECIVIL,r.TAMUN,r.CCAA,'trim', 'alone',r.alone,'awake',r.awake)
    prev=None
    for j in range(144):
        who='solo' if S[i,j] else '+'.join(k[2:] for k in W if W[k][i,j])
        cur=(A[i,j],who,L[i,j],DV[i,j])
        if cur!=prev:
            t=4*60+j*10;print(f'{t//60%24:02d}:{t%60:02d}',lab.get(A[i,j],A[i,j])[:50],'|',who,'|',L[i,j],'|dev' if DV[i,j] else '')
        prev=cur
