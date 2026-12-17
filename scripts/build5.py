import json,csv,collections
C='dcatehpfsxvoy'
p=json.load(open('/tmp/work/people.json'))
hh={r['IDHOGAR']:r['CCAA'] for r in csv.DictReader(open('/tmp/dl/x/CSV/EETdhogar_2425.tab',encoding='latin1'),delimiter='\t')}
S=json.load(open('/mnt/project-files/simulacion/shares.json'))
cc={}
for day in '1234':
    acc=collections.defaultdict(lambda:[[0.0]*13 for _ in range(72)]);W=collections.Counter()
    for k,(s,dd,w,sx,age) in p.items():
        if dd!=day:continue
        c=hh[k.split('|')[0]];W[c]+=w;A=acc[c]
        for i,ch in enumerate(s):A[i//2][C.index(ch)]+=w/2
    cc[day]={c:[[round(x/W[c]*1000) for x in r] for r in A] for c,A in acc.items()}
S['ccaa']=cc
json.dump(S,open('/mnt/project-files/simulacion/shares.json','w'),separators=(',',':'))
f=lambda i:'%d:%02d'%(((240+i*20)//60)%24,(240+i*20)%60)
names={'01':'Andalucía','02':'Aragón','03':'Asturias','04':'Baleares','05':'Canarias','06':'Cantabria','07':'Castilla y León','08':'Castilla-La Mancha','09':'Cataluña','10':'C. Valenciana','11':'Extremadura','12':'Galicia','13':'Madrid','14':'Murcia','15':'Navarra','16':'País Vasco','17':'La Rioja','18':'Ceuta','19':'Melilla'}
d=cc['1'];D=C.index('d');Cm=C.index('c');V=C.index('v');T=C.index('t')
rows=[]
for c,A in sorted(d.items()):
    wake=next(i for i in range(72) if A[i][D]<500);bed=next(i for i in range(40,72) if A[i][D]>500)
    lun=max(range(24,36),key=lambda i:A[i][Cm]);din=max(range(45,60),key=lambda i:A[i][Cm])
    tv=max(range(54,66),key=lambda i:A[i][V])
    rows.append((names[c],f(wake),f(bed),f(lun),A[lun][Cm]/10,f(din),A[din][Cm]/10,f(tv),A[tv][V]/10,A[22][T]/10))
for r in sorted(rows,key=lambda r:r[1]):print(r)
