import json
H=json.load(open('/mnt/project-files/simulacion/hist.json'))
f='/mnt/project-files/simulacion/index.html';s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:70]; s=s.replace(a,b)
DUR='https://www.eldiario.es/economia/maria-Angeles-Duren_0_753124791.html'
html='''<section class="band"><div class="in">
 <h2>Quince años después: más gimnasio, menos madrugadas</h2>
 <div class="story">
 <p>Los microdatos de la edición anterior, de 2009-2010, permiten ver cuánto ha cambiado el día en España. El cambio más llamativo está en el gimnasio: en un día cualquiera, el 11% de la población de 10 años o más hace gimnasia o fitness, frente al 4% de hace quince años. Entre los jóvenes de 15 a 29 años, la proporción se ha casi triplicado, del 6% al 17%. Pasear, en cambio, ha caído del 30% al 23%.</p>
 <p>La madrugada del sábado se ha vaciado. Entre la 1:00 y las 3:00, el 19% de los jóvenes de 15 a 29 años estaba en 2009-2010 de fiesta, con amigos o de ocio. Ahora es el 10%. La encuesta no tiene un código para la discoteca, que va dentro de la vida social y la diversión, pero el desplome nocturno es claro. Las fiestas y celebraciones, en cambio, se mantienen en torno al 1,5% de la población cada día, y el cine ha pasado del 1% al 0,4%.</p>
 <p>En casa, la brecha entre mujeres y hombres se ha estrechado, aunque no por la vía que se esperaría. Ellas han pasado de 3 h 17 min diarios de tareas del hogar a 2 h 44 min, mientras que ellos siguen prácticamente igual, en torno a hora y media. La diferencia baja de 108 a 73 minutos casi solo porque ellas hacen menos. Es lo que María Ángeles Durán describía en 2018: «el hueco que hemos dejado en los cuidados no lo han ocupado los varones» (<a href="DURURL">elDiario.es</a>). Mientras, dormimos 19 minutos más que entonces y los jóvenes dedican 30 minutos al día a juegos y videojuegos, casi el doble que en 2009-2010.</p>
 </div>
 <div class="mapc"><label for="hgrp">Ver</label> <select id="hgrp"><option value="all">toda la población</option><option value="m">mujeres</option><option value="h">hombres</option><option value="j">jóvenes de 15 a 29 años</option></select> <label for="hmet">medido en</label> <select id="hmet"><option value="1">% que lo hace en un día</option><option value="0">minutos al día de media</option></select></div>
 <div class="hkey"><span><i class="o9"></i>2009-2010</span><span><i class="o24"></i>2024-2025</span></div>
 <div id="hist" class="hist"></div>
 <p class="note">Media de todos los días de la semana, con los diarios ponderados de cada edición. «De fiesta la madrugada del sábado» es el porcentaje de tiempo entre la 1:00 y las 3:00 del sábado al domingo dedicado a vida social o diversión, sin contar llamadas ni mensajes. Algunos códigos cambiaron entre ediciones: en 2024-2025 «televisión y vídeo» incluye las plataformas de series.</p>
</div></section>
'''.replace('DURURL',DUR)
rep('<section class="band"><div class="in">\n <h2>El oeste se levanta más tarde</h2>',html+'<section class="band"><div class="in">\n <h2>El oeste se levanta más tarde</h2>')
rep("#occ{display:block}","""#occ{display:block}
.hkey{display:flex;gap:18px;font-size:14px;color:var(--mute);margin:4px 0 10px}.hkey i{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:6px;vertical-align:-1px}
.o9{background:#fff;border:2px solid #9a9a9a}.o24{background:#d7263d}
.hist{display:grid;gap:2px}
.hr{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr) 8.5em;gap:12px;align-items:center;padding:6px 0;border-bottom:1px solid var(--line);font-size:15px}
.ht{position:relative;height:18px}.ht s{position:absolute;top:8px;height:2px;background:#bbb;text-decoration:none}
.ht b{position:absolute;top:2px;width:14px;height:14px;border-radius:50%;margin-left:-7px}
.ht .a{background:#fff;border:2px solid #9a9a9a}.ht .c{background:#d7263d}
.hr em{font-style:normal;text-align:right;font-variant-numeric:tabular-nums;font-size:14px}.hr em small{color:var(--mute)}
@media(max-width:600px){.hr{grid-template-columns:minmax(0,1fr) 7.5em}.ht{grid-column:1/3;grid-row:2}}""")
js=r'''
// ---- 2009-2010 vs 2024-2025
const HIST=HISTDATA;
const HL=[['gimnasia','Gimnasio y fitness'],['deporte','Ejercicio físico (todo)'],['andar','Pasear'],['noche','De fiesta la madrugada del sábado'],['social','Vida social'],['fiestas','Fiestas y celebraciones'],['cine','Ir al cine'],['juegos','Juegos y videojuegos'],['tv','Televisión y vídeo'],['lectura','Leer'],['hogar','Tareas del hogar'],['cuidados','Cuidar a otros'],['trabajo','Trabajo pagado'],['estudio','Estudios'],['dormir','Dormir']];
function renderHist(){
 const g=$('hgrp').value,mt=+$('hmet').value,A=HIST['2009'][g],B=HIST['2024'][g];
 const rows=HL.map(([k,l])=>{const pc=k==='noche'||mt===1;return[l,k==='noche'?A[k]:A[k][mt],k==='noche'?B[k]:B[k][mt],pc,k]}).filter(r=>!(r[4]==='dormir'&&r[3])&&!(r[4]==='noche'&&mt===0));
 $('hist').innerHTML=rows.map(([l,a,b,pc])=>{const mx=Math.max(a,b)*1.15||1,fa=a/mx*100,fb=b/mx*100,u=pc?'%':' min',d=b-a,f=v=>pc?v.toFixed(1).replace('.',','):String(Math.round(v));
  return`<div class="hr"><span>${esc(l)}</span><div class="ht"><s style="left:${Math.min(fa,fb)}%;width:${Math.abs(fb-fa)}%"></s><b class="a" style="left:${fa}%"></b><b class="c" style="left:${fb}%"></b></div><em>${f(a)} → <strong>${f(b)}${u}</strong><br><small>${d>=0?'+':'−'}${f(Math.abs(d))}${pc?' puntos':' min'}</small></em></div>`}).join('');
}
$('hgrp').addEventListener('change',renderHist);$('hmet').addEventListener('change',renderHist);renderHist();
'''.replace('HISTDATA',json.dumps(H,separators=(',',':')))
rep("\nfunction renderAvg(){",js+"\nfunction renderAvg(){")
rep(' <p>Fuentes de las citas:',' <p>La comparación con 2009-2010 usa los microdatos de esa edición (diarios de 6:00 a 6:00) y los mismos códigos de actividad cuando existen en ambas.</p>\n <p>Fuentes de las citas:')
open(f,'w').write(s)
