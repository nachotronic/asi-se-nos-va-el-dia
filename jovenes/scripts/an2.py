import pickle,numpy as np,json
exec(open('/tmp/jov/an.py').read().split("R={}")[0])
E=pickle.load(open('/tmp/work/E.pkl','rb'))
HOME={'2024':['10'],'2009':['11'],'2002':['12']}
out={}
def clk(i):m=(240+i*10)%1440;return f"{m//60}:{m%60:02d}"
for y,e in E.items():
    A=e['A'];m=(e['age']>=15)&(e['age']<=29);o={}
    # screens main or secondary (2009/2024)
    if y!='2002':
        q=wts(e['day'][m],e['w'][m]);Am=A[m];Bm=e['B'][m]
        both=isin(Am,SCR[y])|isin(Bm,SCR[y])
        o['scr_any']=round(float(q@both.sum(1))*10,1)
    # night: fri+sat diaries
    for lab,days in (('finde',['2','3']),('lab',['1'])):
        mm=m&np.isin(e['day'],days);q=wts(e['day'][mm],e['w'][mm],days)
        Am=A[mm];Lm=e['L'][mm]
        awake=Am!='011'
        outh=awake&~np.isin(Lm,HOME[y]+SECOND[y]+['  ',''])
        bar=awake&(Lm==BAR[y])
        o[lab]={'awake':np.round(100*(q@awake),1).tolist(),'out':np.round(100*(q@outh),1).tolist(),'bar':np.round(100*(q@bar),1).tolist(),
                'out_any_0_4':round(100*float(q@outh[:,120:].any(1)),1),'out_any_1_4':round(100*float(q@outh[:,126:].any(1)),1),'n':int(mm.sum())}
        sl=100-np.array(o[lab]['awake'])
        o[lab]['bed50']=clk(next(i for i in range(100,144) if sl[i]>50)) if any(sl[100:]>50) else None
        o[lab]['up50']=clk(next(i for i in range(12,90) if sl[i]<50))
        print(y,lab,'n',mm.sum(),'awake 0:00',o[lab]['awake'][120],'1:00',o[lab]['awake'][126],'2:00',o[lab]['awake'][132],'3:00',o[lab]['awake'][138],
              '| out 23:00',o[lab]['out'][114],'1:00',o[lab]['out'][126],'2:00',o[lab]['out'][132],'3:00',o[lab]['out'][138],'| bar 1:00',o[lab]['bar'][126],'| anyout0-4',o[lab]['out_any_0_4'],'1-4',o[lab]['out_any_1_4'],'bed50',o[lab]['bed50'],'up50',o[lab]['up50'])
    # gym curve all days
    q=wts(e['day'][m],e['w'][m]);o['gymcurve']=np.round(100*(q@(A[m]=='615')),2).tolist()
    sp=np.isin(A[m],['612','613','614','615','616','619','617','610'])
    o['sportcurve']=np.round(100*(q@sp),2).tolist()
    out[y]=o
    if 'scr_any' in o: print(y,'scr main or sec',o['scr_any'])
# 2024 dispo by activity
e=E['2024'];m=(e['age']>=15)&(e['age']<=29);q=wts(e['day'][m],e['w'][m]);Am=e['A'][m];X=e['X'][m]
G={'Dormir':'01','Comer':'02','Aseo':'03','Trabajo':'1','Estudios':'2','Hogar':'3','Vida social':'5','Deporte':'6','Aficiones/juegos/ordenador':'7','Medios (tv, lectura, radio)':'8','Trayectos':'9'}
tot=0
for g,p in G.items():
    msk=np.char.startswith(Am,p);mn=float(q@msk.sum(1))*10;dv=float(q@(msk&X).sum(1))*10;tot+=dv
    print(f'{g:30s} {mn:6.0f} min, con dispositivo {dv:5.0f} ({100*dv/max(mn,1e-9):.0f}%)')
print('total dispo',tot)
json.dump(out,open('/tmp/work/night.json','w'))
