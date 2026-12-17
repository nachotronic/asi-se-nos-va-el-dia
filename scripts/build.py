import json, random, math, collections, re
p=json.load(open('/tmp/work/people.json'))
C='dcatehpfsxvoy'
random.seed(7)
out={'days':{}}
for day in '1234':
    ps=[v for v in p.values() if v[1]==day]
    W=sum(v[2] for v in ps)
    share=[[0.0]*len(C) for _ in range(144)]
    mins=collections.Counter()
    for s,_,w,sx,age in ps:
        for i,ch in enumerate(s):
            share[i][C.index(ch)]+=w
    share=[[round(x/W*1000) for x in row] for row in share]   # per mil
    mins={ch:round(sum(share[i][j] for i in range(144))*10/1000) for j,ch in enumerate(C)}
    keyed=sorted(ps,key=lambda v: -random.random()**(1/v[2]))[:1000]
    rle=lambda s:''.join(m.group(0)[0]+str(len(m.group(0))) for m in re.finditer(r'(.)\1*',s))
    people=[[ 'h' if v[3]=='1' else 'm', v[4], rle(v[0])] for v in keyed]
    out['days'][day]={'n':len(ps),'share':share,'mins':mins,'people':people}
    print(day,len(ps),mins)
json.dump(out,open('/tmp/work/data.json','w'),separators=(',',':'))
