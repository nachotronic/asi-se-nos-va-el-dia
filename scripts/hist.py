import json,collections
def load09():
    mh={}
    for l in open('/tmp/dl0910/x/MHOGAR.TXT',encoding='latin1'):
        mh[l[:7]]=(l[7],int(l[14:17] or -1))
    P={}
    for l in open('/tmp/dl0910/x/DIARIO2.TXT',encoding='latin1'):
        k=l[:7]
        if k not in P:
            d=l[8];P[k]={'day':'1' if d in'1234' else {'5':'2','6':'3','7':'4'}[d],'w':float(l[28:44])/1e10,'sx':'h' if mh[k][0]=='1' else 'm','age':mh[k][1],'a':['']*144,'off':12}
        P[k]['a'][int(l[9:12])-1]=l[12:15]
    return P
def load24():
    import csv
    mh={}
    for r in csv.DictReader(open('/tmp/dl/x/CSV/EETmhogar_2425.tab',encoding='latin1'),delimiter='\t'):
        mh[r['IDHOGAR']+r['NPERS']]=(r['SEXO'],int(r['EDAD'] or -1))
    P={}
    for r in csv.DictReader(open('/tmp/dl/x/CSV/EETdiario2_2425.tab',encoding='latin1'),delimiter='\t'):
        k=r['IDHOGAR']+r['NPERS']
        if k not in P:
            P[k]={'day':r['DDIASEM'],'w':float(r['FACTORF']),'sx':'h' if mh[k][0]=='1' else 'm','age':mh[k][1],'a':['']*144,'off':0}
        P[k]['a'][int(r['INTERVALO'])-1]=r['APRIN']
    return P
G={'dormir':lambda c:c=='011','hogar':lambda c:c[:2] in('31','32','33','34','35','36','37'),'cuidados':lambda c:c[:2] in('38','39'),
 'trabajo':lambda c:c[0]=='1','tv':lambda c:c in('821','822'),'gimnasia':lambda c:c=='615','deporte':lambda c:c[:2]=='61','andar':lambda c:c=='611',
 'fiestas':lambda c:c=='513','social':lambda c:c in('511','512','513','519'),'cine':lambda c:c=='521','lectura':lambda c:c[:2]=='81','juegos':lambda c:c[:2]=='73','estudio':lambda c:c[0]=='2','comer':lambda c:c[:2]=='02','aseo':lambda c:c[:2]=='03','trayectos':lambda c:c[0]=='9','compras':lambda c:c[:2]=='36','voluntariado':lambda c:c[0]=='4','ordenador':lambda c:c[:2] in('71','72'),'musica':lambda c:c[:2]=='83','pantallas':lambda c:c[:2] in('72','73','82')}
DW={'1':4/7,'2':1/7,'3':1/7,'4':1/7}
def stats(P,filt):
    out={}
    tw=collections.Counter()
    for p in P.values():
        if filt(p): tw[p['day']]+=p['w']
    for g,f in G.items():
        mins=0;part=0
        for p in P.values():
            if not filt(p):continue
            n=sum(1 for c in p['a'] if c and f(c))
            wt=p['w']/tw[p['day']]*DW[p['day']]
            mins+=wt*n*10;part+=wt*(n>0)
        out[g]=[round(mins,1),round(part*100,1)]
    return out
def night(P,filt,start):
    # saturday night 01:00-03:00 doing social/diversion
    tw=0;s=0
    for p in P.values():
        if p['day']!='3' or not filt(p):continue
        idx=range(start,start+12);tw+=p['w']
        s+=p['w']*sum(1 for i in idx if p['a'][i][:2] in('51','52') and p['a'][i] not in('514','515','516'))/12
    return round(s/tw*100,1)
res={}
for name,P,st in [('2009',load09(),114),('2024',load24(),126)]:
    R={}
    for lab,f in [('all',lambda p:p['age']>=10),('m',lambda p:p['sx']=='m' and p['age']>=10),('h',lambda p:p['sx']=='h' and p['age']>=10),('j',lambda p:15<=p['age']<30)]:
        R[lab]=stats(P,f);R[lab]['noche']=night(P,f,st)
    res[name]=R
json.dump(res,open('/mnt/project-files/simulacion/hist.json','w'),indent=0)
for g in list(G)+['noche']:
    print(g,{e:{k:res[e][k][g] for k in res[e]} for e in res})
