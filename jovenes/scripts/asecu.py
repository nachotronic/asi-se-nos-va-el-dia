import numpy as np, pickle
E=pickle.load(open('/tmp/work/E.pkl','rb'))
raw=np.fromfile('/tmp/dl/x/md_EETdiario2_2425.txt',dtype='S1').reshape(-1,47)
n=raw.shape[0]//144
E['2024']['B']=raw[:,17:20].copy().view('S3').ravel().astype('U3').reshape(n,144)
rows={}
for l in open('/tmp/dl0910/x/DIARIO2.TXT',encoding='latin1'):
    k=l[:7]
    if k not in rows: rows[k]=['']*144
    rows[k][int(l[9:12])-1]=l[16:19]
E['2009']['B']=np.roll(np.array([rows[k] for k in E['2009']['key']]),12,1)
B=[]
for l in open('/tmp/dl0203/x/datos di.txt',encoding='latin1'):
    B.append([l[10+13*j+4:10+13*j+6] for j in range(144)])
E['2002']['B']=np.roll(np.array(B),12,1)
import collections
for y in E: print(y,collections.Counter(E[y]['B'].ravel()).most_common(15))
pickle.dump(E,open('/tmp/work/E.pkl','wb'))
