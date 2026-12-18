import pickle,numpy as np
exec(open('/tmp/jov/an.py').read().split("R={}")[0])
E=pickle.load(open('/tmp/work/E.pkl','rb'))
HOME={'2024':['10'],'2009':['11'],'2002':['12']}
def show(e,i,y):
    A=e['A'][i];L=e['L'][i];prev=None;s=[]
    for t in range(144):
        k=(A[t],L[t])
        if k!=prev:
            mm=(240+t*10)%1440;s.append(f"{mm//60}:{mm%60:02d} {A[t]}@{L[t]}");prev=k
    print(y,e['key'][i],e['age'][i],e['sex'][i],e['day'][i],' | '.join(s));print()
import random;random.seed(3)
e=E['2009']
c=[i for i in range(len(e['age'])) if 20<=e['age'][i]<=24 and e['day'][i]=='3' and e['L'][i][126]=='21' and e['L'][i][138] not in HOME['2009']]
for i in random.sample(c,min(4,len(c))): show(e,i,'2009')
e=E['2024']
c=[i for i in range(len(e['age'])) if 20<=e['age'][i]<=24 and e['day'][i]=='3' and (e['A'][i]=='615').any() and e['A'][i][126]=='011' and isin(e['A'][i][108:126],SCR['2024']).sum()>=6]
print(len(c))
for i in random.sample(c,min(4,len(c))): show(e,i,'2024')
