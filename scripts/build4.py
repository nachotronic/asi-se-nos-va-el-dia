import json,csv,collections
C='dcatehpfsxvoy'
p=json.load(open('/tmp/work/people.json'))
dh=json.load(open('/tmp/dl/x/dr_EETdhogar_2425.json'))['codelists']
hh={r['IDHOGAR']:(r['CCAA'],r['TAMUN']) for r in csv.DictReader(open('/tmp/dl/x/CSV/EETdhogar_2425.tab',encoding='latin1'),delimiter='\t')}
D=json.load(open('/mnt/project-files/simulacion/data.json'))
for day in '1234':
    acc=collections.defaultdict(lambda:{'n':0,'w':0.0,'m':[0.0]*13,'wk':[0.0]*48})
    for k,(s,dd,w,sx,age) in p.items():
        if dd!=day: continue
        cc,tm=hh.get(k.split('|')[0],('',''))
        for key in ('ccaa:'+cc,'mun:'+tm):
            A=acc[key];A['n']+=1;A['w']+=w
            for i,ch in enumerate(s):
                A['m'][C.index(ch)]+=w*10
                if ch=='t':A['wk'][i//3]+=w/3
    for key,A in acc.items():
        D['days'][day]['grp'][key]={'n':A['n'],'m':[round(x/A['w']) for x in A['m']],'wk':[round(x/A['w']*100) for x in A['wk']]}
D['ccaa']=dh['T_CCAA']
json.dump(D,open('/mnt/project-files/simulacion/data.json','w'),separators=(',',':'),ensure_ascii=False)
print(dh['T_CCAA'])
g=D['days']['1']['grp']
for k in sorted(g):
  if k.startswith(('ccaa','mun')): print(k,g[k]['n'],[g[k]['m'][C.index(c)] for c in 'dtvhy'])
