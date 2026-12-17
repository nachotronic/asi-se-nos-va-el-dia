import csv, sys, random, json, collections
D='/tmp/dl/x/CSV/'
def rows(f):
    with open(D+f, encoding='latin1') as fh:
        r=csv.reader(fh, delimiter='\t')
        h=next(r)
        for x in r: yield dict(zip(h,x))
# category map
def cat(a):
    a=int(a) if a else -1
    if a in (11,): return 'd'          # dormir
    if a==21: return 'c'               # comer
    if 12<=a<=39: return 'a'           # aseo y salud
    if 100<=a<200: return 't'          # trabajo
    if 200<=a<300: return 'e'          # estudios
    if 360<=a<370: return 'p'          # compras y gestiones
    if 380<=a<400 or 421<=a<=429: return 'f' # cuidar a otros
    if 300<=a<400: return 'h'          # tareas del hogar
    if 400<=a<520: return 's'          # vida social y participación
    if 600<=a<700: return 'x'          # deporte y paseo
    if 720<=a<740 or 820<=a<830: return 'v' # pantallas
    if 500<=a<900: return 'o'          # ocio y cultura
    if 900<=a<1000: return 'y'         # trayectos
    return '?'
mh={}
for r in rows('EETmhogar_2425.tab'):
    mh[(r['IDHOGAR'],r['NPERS'])]=(r['SEXO'],int(r['EDAD'] or -1))
seq=collections.defaultdict(lambda:['?']*144); meta={}
raw=collections.Counter()
for r in rows('EETdiario2_2425.tab'):
    k=(r['IDHOGAR'],r['NPERS'])
    seq[k][int(r['INTERVALO'])-1]=cat(r['APRIN'])
    if k not in meta: meta[k]=(r['DDIASEM'],float(r['FACTORF']))
print('persons',len(seq), 'unknown slots', sum(s.count('?') for s in seq.values()))
print(collections.Counter(m[0] for m in meta.values()))
json.dump({'|'.join(k):[''.join(seq[k]),meta[k][0],meta[k][1],*mh.get(k,('?',-1))] for k in seq}, open('/tmp/work/people.json','w'))
