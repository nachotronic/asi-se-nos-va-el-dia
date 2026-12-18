import numpy as np, pickle
dmap={'1':'1','2':'1','3':'1','4':'1','5':'2','6':'3','7':'4'}
E={}
# 2024 fixed width, 46 chars/line incl newline
raw=np.fromfile('/tmp/dl/x/md_EETdiario2_2425.txt',dtype='S1').reshape(-1,47)
n=raw.shape[0]//144
s=lambda a,b: raw[:,a-1:b-1].copy().view(f'S{b-a}').ravel().astype(f'U{b-a}')
key=s(1,8).reshape(n,144)[:,0]; iv=s(10,13).astype(int).reshape(n,144)
assert (iv==np.arange(1,145)).all()
A=s(15,18).reshape(n,144);L=s(13,15).reshape(n,144);X=(s(28,29)=='1').reshape(n,144);S=(s(21,22)=='1').reshape(n,144)
O=((s(26,27)=='1')|(s(27,28)=='1')).reshape(n,144)
day=s(9,10).reshape(n,144)[:,0]; w=s(29,46).reshape(n,144)[:,0].astype(float)
mh={l[:7]:(l[12],int(l[17:20])) for l in open('/tmp/dl/x/md_EETmhogar_2425.txt',encoding='latin1') if l[17:20].strip().isdigit()}
ci={l[:7]:(l[10],l[39]) for l in open('/tmp/dl/x/md_EETcindiv_2425.txt',encoding='latin1')}
E['2024']=dict(A=A,L=L,X=X,S=S,O=O,day=day,w=w,age=np.array([mh[k][1] for k in key]),sex=np.array(['h' if mh[k][0]=='1' else 'm' for k in key]),key=key,act=np.array([ci.get(k,('',''))[0] for k in key]),home='10')
# 2009
rows={}
for l in open('/tmp/dl0910/x/DIARIO2.TXT',encoding='latin1'):
    k=l[:7]
    if k not in rows: rows[k]=[dmap[l[8]],float(l[28:44])/1e10,['']*144,['']*144,[False]*144,[False]*144,[False]*144]
    i=int(l[9:12])-1;r=rows[k];r[2][i]=l[12:15];r[3][i]=l[20:22];r[4][i]=l[15]=='1';r[5][i]=l[22]=='1';r[6][i]=l[27]=='1'
mh9={l[:7]:(l[7],int(l[14:17] or -1)) for l in open('/tmp/dl0910/x/MHOGAR.TXT',encoding='latin1')}
K=list(rows);R=lambda j,dt=None:np.roll(np.array([rows[k][j] for k in K]),12,1)
E['2009']=dict(A=R(2),L=R(3),X=R(4),S=R(5),O=R(6),day=np.array([rows[k][0] for k in K]),w=np.array([rows[k][1] for k in K]),age=np.array([mh9[k][1] for k in K]),sex=np.array(['h' if mh9[k][0]=='1' else 'm' for k in K]),key=np.array(K),home='11')
# 2002
mh={l[:7]:(l[8],int(l[29:32])) for l in open('/tmp/dl0203/x/datos mh.txt',encoding='latin1')}
K=[];A=[];L=[];X=[];S=[];O=[];day=[];w=[]
for l in open('/tmp/dl0203/x/datos di.txt',encoding='latin1'):
    K.append(l[:7]);day.append(dmap[l[9]]);w.append(float(l[1896:1907])/1e6*float(l[1907:1913])/1e5)
    bl=[l[10+13*j:23+13*j] for j in range(144)]
    A.append([b[:3] for b in bl]);L.append([b[11:13] for b in bl]);X.append([b[10]=='1' for b in bl]);S.append([b[6]=='1' for b in bl]);O.append([b[9]=='1' for b in bl])
r=lambda x:np.roll(np.array(x),12,1)
E['2002']=dict(A=r(A),L=r(L),X=r(X),S=r(S),O=r(O),day=np.array(day),w=np.array(w),age=np.array([mh[k][1] for k in K]),sex=np.array(['h' if mh[k][0]=='1' else 'm' for k in K]),key=np.array(K),home='12')
for y,e in E.items():
    print(y,e['A'].shape,np.unique(e['day'],return_counts=True))
    import collections
    print(' lugar',collections.Counter(e['L'].ravel()).most_common(12))
    print(' X',e['X'].mean())
pickle.dump(E,open('/tmp/work/E.pkl','wb'))
