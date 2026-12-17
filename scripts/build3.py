import json
C='dcatehpfsxvoy'
p=json.load(open('/tmp/work/people.json'))
AG=[('all',0,200),('10',10,15),('15',15,25),('25',25,35),('35',35,45),('45',45,55),('55',55,65),('65',65,75),('75',75,200)]
out={}
for day in '1234':
    D={}
    for sx in ['all','m','h']:
        for ak,a0,a1 in AG:
            ps=[v for v in p.values() if v[1]==day and a0<=v[4]<a1 and (sx=='all' or (v[3]=='6')==(sx=='m'))]
            W=sum(v[2] for v in ps)
            sh=[[0.0]*13 for _ in range(72)]
            for s,_,w,_,_ in ps:
                for i,ch in enumerate(s): sh[i//2][C.index(ch)]+=w/2
            D[sx+'|'+ak]={'n':len(ps),'s':[[round(x/W*1000) for x in r] for r in sh]}
    out[day]=D
json.dump(out,open('/mnt/project-files/simulacion/shares.json','w'),separators=(',',':'))
print(min(v['n'] for d in out.values() for v in d.values()))
