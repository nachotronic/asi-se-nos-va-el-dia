exec(open('/tmp/tt/base.py').read())
O=B[B.TELETRAB.isin(['1','6'])].copy()
O['tt']=(O.TELETRAB=='1')
O['int']=O.JOR_TELETRAB.fillna('0')
print('N ocupados',len(O),'pop',O.w.sum()/1e6)
print('teletrabaja %',round(100*wshare(O,O.tt),1))
for c in ['1','2','3','4']: print(' jor',c,round(100*wshare(O,O.int==c),1))
print('TRABCASA (no TT) sí/parte', round(100*wshare(O,O.TRABCASA.isin(['1','2'])),1))
def by(col,lab=None,d=O):
    r=d.groupby(col).apply(lambda x: pd.Series({'pct':100*wshare(x,x.tt),'n':len(x),'todos':100*wshare(x,x.int=='1')}))
    print('--',col); print(r.round(1))
O['edadg']=pd.cut(O.EDAD,[15,24,34,44,54,64,99])
O['isco1']=O.ISCO.str[0]
O['estg']=O.ESTUDIOS.map(lambda s: 'univ' if s in ('6','7','8') else ('fp sup' if s=='5' else ('secund' if s in ('3','4') else 'basica')))
O['hijos']=O.NMH10.astype(float)>0
for c in ['SEXO','edadg','isco1','ISCO','estg','INGRESOSH','CCAA','TAMUN','EMPRESARIO','hijos','JOR_COMP','NACE']: by(c)
O.to_parquet('/tmp/tt/O.parquet')
