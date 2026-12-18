import pandas as pd, numpy as np
P=pd.read_pickle('/tmp/an/P2.pkl'); P=P[P.INGRESOSH!='9']
cols=['dormir','trabajo','hogar','cocinar','limpiar','ninos','cuidar_adultos','voluntariado','vida_social','redes_mensajes','cultura','descanso','pasear','deporte','tv','plataformas','videos_internet','videojuegos','pantallas','leer_libros','leer_prensa','radio','trayectos','trayecto_trabajo','compras','comer','enfermo','solo','solo_despierto','con_amigos','dispositivo','en_casa','coche','transp_publico','a_pie','bici','bar_rest','segunda_res','hotel','playa_campo']
def wm(g,c): return np.average(g[c],weights=g.w)
def tab(S,title):
    print('\n###',title, 'n=',len(S))
    r=S.groupby('INGRESOSH').apply(lambda g: pd.Series({c:wm(g,c) for c in cols}))
    r=r.T.round(0); r['Q5-Q1']=r['5']-r['1']; r['ratio']=(r['5']/r['1']).round(2)
    print(r.to_string())
tab(P,'todos 10+')
tab(P[(P.EDAD>=25)&(P.EDAD<=64)],'25-64')
