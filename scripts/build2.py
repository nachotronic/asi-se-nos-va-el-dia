import json, csv, random, re, collections
C='dcatehpfsxvoy'
p=json.load(open('/tmp/work/people.json'))
ind={}
for r in csv.DictReader(open('/tmp/dl/x/CSV/EETcindiv_2425.tab',encoding='latin1'),delimiter='\t'):
    ind[r['IDHOGAR']+'|'+r['NPERS']]=r
SIT={'1':'ocu','2':'par','3':'est','4':'jub','6':'hog','5':'otr','7':'otr','8':'otr','':'men'}
def attrs(k):
    r=ind.get(k,{})
    a={'sit':SIT.get(r.get('IRELACTIV',''),'otr')}
    isco=r.get('ISCO','')
    if isco and isco[0] in '123456789': a['occ']=isco[0]
    if r.get('JOR_COMP') in ('1','6'): a['jor']={'1':'comp','6':'parc'}[r['JOR_COMP']]
    e=r.get('EMPRESARIO','')
    if e in '1234' and e: a['emp']={'1':'acem','2':'asin','3':'priv','4':'pub'}[e]
    t=r.get('TELETRAB','')
    if t=='6': a['tel']='no'
    elif t=='1': a['tel']={'1':'t4','2':'t3','3':'t2','4':'t1'}.get(r.get('JOR_TELETRAB',''),None)
    return {k:v for k,v in a.items() if v}
GROUPINGS=['sit','occ','jor','emp','tel']
random.seed(7)
out={'days':{},'groups':{}}
for day in '1234':
    ps=[(k,v) for k,v in p.items() if v[1]==day]
    W=sum(v[2] for _,v in ps)
    share=[[0.0]*13 for _ in range(144)]
    for k,(s,_,w,sx,age) in ps:
        for i,ch in enumerate(s): share[i][C.index(ch)]+=w
    share=[[round(x/W*1000) for x in row] for row in share]
    mins={ch:round(sum(share[i][j] for i in range(144))*10/1000) for j,ch in enumerate(C)}
    # groups
    acc=collections.defaultdict(lambda:{'n':0,'w':0.0,'m':[0.0]*13,'wk':[0.0]*48})
    for k,(s,_,w,sx,age) in ps:
        a=attrs(k)
        for g in GROUPINGS:
            if g in a:
                A=acc[g+':'+a[g]];A['n']+=1;A['w']+=w
                for i,ch in enumerate(s):
                    A['m'][C.index(ch)]+=w*10
                    if ch=='t': A['wk'][i//3]+=w/3
    grp={key:{'n':A['n'],'m':[round(x/A['w']) for x in A['m']],'wk':[round(x/A['w']*100) for x in A['wk']]} for key,A in acc.items()}
    random.seed(int(day)*11)
    keyed=sorted(ps,key=lambda kv: -random.random()**(1/kv[1][2]))[:1000]
    rle=lambda s:''.join(m.group(0)[0]+str(len(m.group(0))) for m in re.finditer(r'(.)\1*',s))
    people=[['h' if v[3]=='1' else 'm', v[4], rle(v[0]), attrs(k)] for k,v in keyed]
    out['days'][day]={'n':len(ps),'share':share,'mins':mins,'people':people,'grp':grp}
    print(day,{k:v['n'] for k,v in sorted(grp.items())})
json.dump(out,open('/mnt/project-files/simulacion/data.json','w'),separators=(',',':'),ensure_ascii=False)
