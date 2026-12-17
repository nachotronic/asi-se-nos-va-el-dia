import json,math
t=json.load(open('/tmp/atlas/x/package/es/autonomous_regions.json'))
sc,tr=t['transform']['scale'],t['transform']['translate']
arcs=[]
for a in t['arcs']:
    x=y=0;pts=[]
    for dx,dy in a:
        x+=dx;y+=dy;pts.append((x*sc[0]+tr[0],y*sc[1]+tr[1]))
    arcs.append(pts)
def arc(i):
    return arcs[i] if i>=0 else arcs[~i][::-1]
def ring(idx):
    out=[]
    for i in idx:
        a=arc(i);out.extend(a if not out else a[1:])
    return out
def dp(pts,eps):
    if len(pts)<3:return pts
    (x1,y1),(x2,y2)=pts[0],pts[-1];dx,dy=x2-x1,y2-y1;L=math.hypot(dx,dy) or 1e-9
    i,dm=0,0
    for k in range(1,len(pts)-1):
        d=abs(dy*pts[k][0]-dx*pts[k][1]+x2*y1-y2*x1)/L
        if d>dm:i,dm=k,d
    if dm>eps: return dp(pts[:i+1],eps)[:-1]+dp(pts[i:],eps)
    return [pts[0],pts[-1]]
K=math.cos(math.radians(40))
def proj(lon,lat,cid):
    if cid=='05': lon+=5.2;lat+=7.4
    return (lon*K, -lat)
out={};allp=[]
for g in t['objects']['autonomous_regions']['geometries']:
    cid=g['id']
    if cid=='20':continue
    polys=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]
    d=''
    for poly in polys:
        for r in poly:
            R=ring(r);h=len(R)//2;pts=dp(R[:h+1],0.015)[:-1]+dp(R[h:],0.015)
            if len(pts)<4: continue
            P=[proj(x,y,cid) for x,y in pts];allp+=P
            d+='M'+'L'.join(f'{x:.3f},{y:.3f}' for x,y in P)+'Z'
    out[cid]=d
    if cid in('18','19'):
        pts=ring(polys[0][0]);cx=sum(p[0] for p in pts)/len(pts);cy=sum(p[1] for p in pts)/len(pts)
        out[cid+'c']=proj(cx,cy,cid)
xs=[p[0] for p in allp];ys=[p[1] for p in allp]
# normalise to 0..1000 width
x0,y0=min(xs),min(ys);s=1000/(max(xs)-x0)
def norm(d):
    import re
    return re.sub(r'(-?\d+\.\d+),(-?\d+\.\d+)',lambda m:f'{(float(m.group(1))-x0)*s:.1f},{(float(m.group(2))-y0)*s:.1f}',d)
res={k:(norm(v) if isinstance(v,str) else [round((v[0]-x0)*s,1),round((v[1]-y0)*s,1)]) for k,v in out.items()}
res['_vb']=[1000,round((max(ys)-y0)*s)]
# canary inset box
json.dump(res,open('/mnt/project-files/simulacion/ccaa_geo.json','w'),separators=(',',':'))
print(res['_vb'],len(json.dumps(res)))
