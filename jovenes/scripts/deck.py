import json
D=json.load(open('/tmp/work/emb.json'))
P='/tmp/deck/project/'
def w(n,s): open(P+n,'w').write(s)
deck={"v":5,"createdOnFiles":{"v":1,"at":"2026-12-18T10:52:00Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},
"title":"Del bar al gimnasio · diapositivas","size":"4:5",
"order":["cover","noche","diarios","gym","pantallas"],
"sections":{"s1":{"description":"La noche se acaba antes","start":"cover"},"s2":{"description":"El auge del gimnasio","start":"gym"},"s3":{"description":"Pantallas y cierre","start":"pantallas"}},
"cover":"cover",
"faces":{"source-serif-4":{"family":"Source Serif 4","href":"https://fonts.googleapis.com/css2?family=Source+Serif+4:wght@400..800&display=swap"},
"libre-franklin":{"family":"Libre Franklin","href":"https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400..800&display=swap"}},"designSystems":[]}
w('deck.json',json.dumps(deck,ensure_ascii=False,indent=1))
css='''section{padding:96px 96px 180px;background:#FBFBF8;color:#14161A;font-family:'Libre Franklin',Arial,sans-serif;box-sizing:border-box;display:flex;flex-direction:column}
section.dark{background:#14161A;color:#F2F0EA}
section.red{background:#D7263D;color:#FBFBF8}
.kick{font-size:28px;font-weight:700;color:#D7263D;margin:0 0 28px}
.dark .kick{color:#FF6B7A}
.red .kick{color:#FBFBF8}
h1{font-family:'Source Serif 4',Georgia,serif;font-size:120px;line-height:1.0;font-weight:700;margin:0 0 40px;letter-spacing:-2px}
h2{font-family:'Source Serif 4',Georgia,serif;font-size:64px;line-height:1.08;font-weight:700;margin:0 0 32px}
.lede{font-size:36px;line-height:1.35;color:#4A4D55;margin:0}
.dark .lede{color:#C9C6BE}
.red .lede{color:#FBFBF8}
.body{font-size:32px;line-height:1.4;color:#4A4D55;margin:0 0 24px}
.dark .body{color:#C9C6BE}
.src{position:absolute;left:96px;bottom:64px;width:888px;font-size:24px;color:#6B6E75;margin:0}
.dark .src{color:#9A978F}
.red .src{color:#FBFBF8}
.big{font-family:'Libre Franklin',Arial,sans-serif;font-size:200px;line-height:1;font-weight:800;margin:0;color:#D7263D}
.dark .big{color:#FF6B7A}
.red .big{color:#FBFBF8}
.rows{display:flex;flex-direction:column;gap:36px;margin-top:40px}
.row{display:flex;align-items:center;gap:20px}
.row .y{width:150px;font-size:30px;font-weight:600;margin:0}
.row .bar{height:96px;border-radius:0 6px 6px 0;display:flex;align-items:center;justify-content:flex-end;padding-right:16px;box-sizing:border-box}
.row .bar p{margin:0;font-size:40px;font-weight:800;color:#FBFBF8}
.b0 p{color:#14161A!important}
.b0{background:#C9C9C9}.b1{background:#8E8E8E}.b2{background:#D7263D}
.bar{animation:grow .9s cubic-bezier(.2,.7,.2,1) both}
@keyframes grow{from{transform:scaleX(0);transform-origin:left}to{transform:scaleX(1);transform-origin:left}}
.chart{position:relative;width:888px}
.chart p{position:absolute;margin:0;white-space:nowrap;font-size:24px;color:#6B6E75}
.chart p.lab{font-size:26px;font-weight:700}
.rise{animation:rise .7s ease both}
@keyframes rise{from{opacity:0;transform:translateY(24px)}}
.pair{display:flex;gap:40px}
.pair>div{flex:1}
.pair .num{font-size:120px;font-weight:800;line-height:1;margin:0 0 8px}
.pair .cap{font-size:28px;line-height:1.35;color:#4A4D55;margin:0}
.dark .pair .cap{color:#C9C6BE}
.strip{display:flex;height:120px;width:888px}
.strip i{display:block;flex:1}
.leg{display:flex;flex-wrap:wrap;gap:10px 28px;margin:20px 0 0}
.leg p{margin:0;font-size:26px;display:flex;align-items:center;gap:10px}
.leg span.sw{display:inline-block;width:24px;height:24px;border-radius:4px}
.dlab{font-size:30px;font-weight:800;margin:0 0 12px}
.dtxt{font-size:30px;line-height:1.4;color:#4A4D55;margin:14px 0 0}
'''
w('deck.css',css)
SRC='<p class="src">Fuente: INE, Encuesta de Empleo del Tiempo 2002-03, 2009-10 y 2024-25. Jóvenes de 15 a 29 años. Elaboración propia.</p>'
S={}
S['cover']=f'''<section id="cover" class="dark" data-transition="fade">
<p class="kick">Así se nos va el día · Los jóvenes</p>
<h1 class="rise">Del bar al gimnasio</h1>
<p class="lede rise" style="animation-delay:.25s">Cómo han cambiado los días de los jóvenes españoles en veinte años: salen menos de noche, entrenan más, duermen más y viven con el móvil en la mano.</p>
<div style="flex:1"></div>
<p class="big rise" style="font-size:120px;white-space:nowrap;animation-delay:.5s">2002 → 2025</p>
{SRC}
<aside>Pieza basada en los diarios de la Encuesta de Empleo del Tiempo del INE, en cuadros de diez minutos.</aside>
</section>'''
def bars(vals,mx,labels=('2002-03','2009-10','2024-25')):
    return '<div class="rows">'+''.join(f'<div class="row"><p class="y">{l}</p><div class="bar b{i}" style="width:{max(v/mx*700,120):.0f}px;animation-delay:{.15+i*.2:.2f}s"><p>{str(v).replace(".",",")} %</p></div></div>' for i,(l,v) in enumerate(zip(labels,vals)))+'</div>'
S['una']=f'''<section id="una">
<p class="kick">La noche se acaba antes</p>
<h2>A la 1:00 de un viernes o sábado, solo el 15 % de los jóvenes sigue fuera de casa</h2>
<p class="body">Despiertos y fuera de su vivienda, de 15 a 29 años:</p>
{bars([35.3,30.6,15.2],40)}
<p class="body" style="margin-top:48px">En bares y restaurantes, a esa hora: <b style="color:#D7263D">6 de cada 100</b>. En 2009 eran 15.</p>
{SRC}
</section>'''
# line chart
W,H=888,600
def pts(arr,mx=70):
    n=len(arr);return ' '.join(f'{i/(n-1)*W:.1f},{H-(v/mx)*H:.1f}' for i,v in enumerate(arr))
MX=70
OUT={y:[r[3]+r[4] for r in D['night'][y]] for y in D['night']}
col={'2002':'#C9C9C9','2009':'#8E8E8E','2024':'#D7263D'}
lines=''.join(f'<polyline points="{pts(OUT[y])}" fill="none" stroke="{col[y]}" stroke-width="{6 if y=="2024" else 4}" stroke-linejoin="round"/>' for y in ('2002','2009','2024'))
grid=''.join(f'<line x1="0" x2="{W}" y1="{H-v/70*H:.0f}" y2="{H-v/70*H:.0f}" stroke="#E3E2DC" stroke-width="2"/>' for v in (0,20,40,60))
cx=42/59*W
svg=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0" aria-label="Porcentaje de jóvenes despiertos y fuera de casa de 18:00 a 4:00 en 2002, 2009 y 2024; a la 1:00 bajan del 35 y 31 % al 15 %">{grid}<line x1="{cx:.0f}" x2="{cx:.0f}" y1="0" y2="{H}" stroke="#14161A" stroke-width="2" stroke-dasharray="6 6"/>{lines}</svg>'
yl=''.join(f'<p style="left:-60px;top:{H-v/70*H-16:.0f}px">{v}%</p>' for v in (20,40,60))
xl=''.join(f'<p style="left:{i/59*W-30:.0f}px;top:{H+12}px">{h}</p>' for i,h in ((0,'18:00'),(18,'21:00'),(36,'0:00'),(54,'3:00')))
labs=f'<p class="lab" style="left:{cx+14:.0f}px;top:{H-OUT["2002"][42]/70*H-64:.0f}px;color:#8E8E8E">2002: 35 %</p><p class="lab" style="left:{cx+14:.0f}px;top:{H-OUT["2009"][42]/70*H-24:.0f}px;color:#6B6E75">2009: 31 %</p><p class="lab" style="left:{cx+14:.0f}px;top:{H-OUT["2024"][42]/70*H+4:.0f}px;color:#D7263D">2024: 15 %</p><p style="left:{cx-40:.0f}px;top:-40px;color:#14161A;font-weight:700">1:00</p>'
S['noche']=f'''<section id="noche">
<p class="kick">La noche se acaba antes</p>
<h2>La curva de la noche se ha hundido después de las doce</h2>
<p class="body">Porcentaje de jóvenes despiertos y fuera de casa, viernes y sábado.</p>
<div class="chart rise" style="height:{H}px;margin:60px 0 0 60px;width:{W-60}px">{svg.replace(f'width="{W}"',f'width="{W-60}"').replace(f'viewBox="0 0 {W} {H}"',f'viewBox="0 0 {W} {H}" preserveAspectRatio="none"')}{yl}{xl}{labs}</div>
{SRC}
</section>'''
A=D['ages']
def dumb():
    out='<div class="rows" style="gap:80px;margin-top:60px">'
    for a in A:
        v=A[a];x0=v['2024']/45*620;x1=v['2009']/45*620
        out+=f'''<div class="row"><p class="y" style="width:140px">{a}</p><div style="position:relative;width:700px;height:60px">
<div style="position:absolute;left:{x0:.0f}px;top:27px;width:{x1-x0:.0f}px;height:6px;background:#D8D7D1"></div>
<div style="position:absolute;left:{x1-18:.0f}px;top:12px;width:36px;height:36px;border-radius:50%;border:5px solid #8E8E8E;background:#FBFBF8;box-sizing:border-box"></div>
<div class="rise" style="position:absolute;left:{x0-20:.0f}px;top:10px;width:40px;height:40px;border-radius:50%;background:#D7263D;animation-delay:.3s"></div>
<p style="position:absolute;left:{x1+30:.0f}px;top:8px;margin:0;font-size:30px;color:#6B6E75;white-space:nowrap">{str(v['2009']).replace('.',',')} %</p>
<p style="position:absolute;left:{max(x0-130,0):.0f}px;top:8px;margin:0;font-size:30px;font-weight:800;color:#D7263D;white-space:nowrap;width:100px;text-align:right">{str(v['2024']).replace('.',',')} %</p></div></div>'''
    return out+'</div>'
S['edades']=f'''<section id="edades">
<p class="kick">La noche se acaba antes</p>
<h2>La caída es mayor en la edad de oro de la noche</h2>
<p class="body">Fuera de casa a la 1:00 de un viernes o sábado, por edad.</p><div class="leg" style="margin:0 0 20px"><p><span class="sw" style="border:5px solid #8E8E8E;border-radius:50%;box-sizing:border-box"></span>2009-10</p><p><span class="sw" style="background:#D7263D;border-radius:50%"></span>2024-25</p></div>
{dumb()}
<p class="body" style="margin-top:56px">De los 20 a los 24 años, la mitad: del 37 % al 18 %.</p>
{SRC}
</section>'''
COLS=['#D8D7D1','#2B6CB0','#2A9D8F','#D7263D','#C98A12','#6A4CE2']
def strip(y):
    s=D['strips'][y];off=(360-s['start'])//10;c=s['c'][off:off+132]
    return '<div class="strip">'+''.join(f'<i style="background:{COLS[k]}"></i>' for k in c)+'</div>'
ticks='<div style="position:relative;height:34px;width:888px">'+''.join(f'<p style="position:absolute;left:{i/132*888-(0 if i==0 else 60 if i==131 else 30):.0f}px;top:6px;margin:0;font-size:22px;color:#6B6E75">{t}</p>' for i,t in ((0,'6:00'),(36,'12:00'),(72,'18:00'),(108,'0:00'),(131,'4:00')))+'</div>'
leg='<div class="leg">'+''.join(f'<p><span class="sw" style="background:{c}"></span>{l}</p>' for c,l in zip(COLS,['Durmiendo','Casa, pantallas','Casa, otra cosa','Bar o restaurante','Fuera, otro sitio','Deporte']))+'</div>'
S['diarios']=f'''<section id="diarios">
<p class="kick">Dos sábados reales</p>
<h2>Dos chicos de 22 años, con quince años de diferencia</h2>
<p class="dlab" style="margin-top:12px">2009</p>{strip('2009')}{ticks}
<p class="dtxt">Queda con amigos en un bar a las 16:40, cena fuera, a las 0:30 sigue de copas. Llega a casa a las 5:50.</p>
<p class="dlab" style="margin-top:44px">2024</p>{strip('2024')}{ticks}
<p class="dtxt">Gimnasio a mediodía, centro comercial por la tarde, mensajes, cena y una serie. A medianoche duerme.</p>
{leg}
<p class="src">Diarios reales de la Encuesta de Empleo del Tiempo (INE), descritos sin datos que identifiquen a nadie.</p>
</section>'''
S['gym']=f'''<section id="gym" class="dark" data-transition="fade">
<p class="kick">El auge del gimnasio</p>
<h2>Uno de cada seis jóvenes hace gimnasia o fitness en un día cualquiera</h2>
<p class="big rise" style="margin:20px 0 8px">17 %</p>
<p class="lede">En 2009 era el 6 %, y en 2002, el 3 %.</p>
<div class="pair" style="margin-top:72px">
<div class="rise" style="animation-delay:.3s"><p class="num" style="color:#F2F0EA">22 %</p><p class="cap">de los hombres jóvenes entrena en un día cualquiera</p></div>
<div class="rise" style="animation-delay:.5s"><p class="num" style="color:#F2F0EA">13 %</p><p class="cap">de las mujeres jóvenes. En 2002 iban más ellas que ellos</p></div>
</div>
<p class="body" style="margin-top:56px">Mientras, pasear cae del 22 % al 12 %.</p>
{SRC}
</section>'''
G=D['gym'];W2,H2=888,420
def gpts(y): return ' '.join(f'{(h-6+.5)/18*W2:.1f},{H2-G[y][h-4]/4.5*H2:.1f}' for h in range(6,24))
gl=''.join(f'<polyline points="{gpts(y)}" fill="none" stroke="{col[y]}" stroke-width="{6 if y=="2024" else 4}" stroke-linejoin="round"/>' for y in ('2002','2009','2024'))
gg=''.join(f'<line x1="0" x2="{W2}" y1="{H2-v/4.5*H2:.0f}" y2="{H2-v/4.5*H2:.0f}" stroke="#E3E2DC" stroke-width="2"/>' for v in (0,1,2,3,4))
pk=(19-6+.5)/18*W2
S['gymhora']=f'''<section id="gymhora">
<p class="kick">El auge del gimnasio</p>
<h2>A las siete de la tarde, cuatro de cada cien jóvenes están entrenando</h2>
<p class="body">Porcentaje de jóvenes haciendo gimnasia o fitness, por hora. Media de la semana.</p><div class="leg"><p><span class="sw" style="background:#C9C9C9;height:8px"></span>2002-03</p><p><span class="sw" style="background:#8E8E8E;height:8px"></span>2009-10</p><p><span class="sw" style="background:#D7263D;height:8px"></span>2024-25</p></div>
<div class="chart rise" style="height:{H2}px;margin-top:56px;margin-left:50px;width:{W2-50}px"><svg width="{W2-50}" height="{H2}" viewBox="0 0 {W2} {H2}" preserveAspectRatio="none" style="position:absolute;left:0;top:0" aria-label="Porcentaje de jóvenes en el gimnasio por hora en 2002, 2009 y 2024; pico del 4 % a las 19:00 en 2024">{gg}{gl}</svg>
{''.join(f'<p style="left:-56px;top:{H2-v/4.5*H2-16:.0f}px">{v}%</p>' for v in (1,2,3,4))}
{''.join(f'<p style="left:{(h-6)/18*(W2-50)-30:.0f}px;top:{H2+12}px">{h}:00</p>' for h in (6,12,18))}
<p class="lab" style="left:{pk/W2*(W2-50)-250:.0f}px;top:-40px;color:#D7263D">2024: 4 % a las 19:00</p>

</div>
<p class="body" style="margin-top:70px">Un sábado a la una de la madrugada hay seis de cada cien en un bar.</p>
{SRC}
</section>'''
S['pantallas']=f'''<section id="pantallas">
<p class="kick">Pantallas</p>
<h2 style="font-size:56px">El diario apenas ve más pantallas. El móvil está debajo de todo lo demás</h2>
<div class="pair" style="margin-top:24px">
<div class="rise"><p class="num" style="color:#8E8E8E">2 h 42</p><p class="cap">de pantalla como actividad principal en 2009</p></div>
<div class="rise" style="animation-delay:.2s"><p class="num" style="color:#14161A">2 h 32</p><p class="cap">en 2024: tele, series, juegos, redes y mensajes</p></div>
</div>
<div style="margin-top:44px;border-top:4px solid #14161A;padding-top:28px" class="rise">
<p class="big" style="font-size:150px">8 h 24</p>
<p class="lede" style="margin-top:12px">al día usan un móvil, una tableta o un ordenador: el <b style="color:#D7263D;white-space:nowrap">57 %</b> del tiempo que están despiertos. También mientras comen, estudian o van de un sitio a otro.</p>
</div>
<div style="flex:1"></div>
<p class="lede" style="font-weight:700;color:#14161A;margin-top:32px;border-top:2px solid #D8D7D1;padding-top:24px">Reportaje completo, con la noche animada: enlace en el primer comentario.</p>
<p class="src">Fuente: INE, EET. La pregunta del dispositivo digital es nueva en 2024-25. Jóvenes de 15 a 29 años.</p>
</section>'''
S['sueno']=f'''<section id="sueno" class="red" data-transition="fade">
<p class="kick">Y duermen más</p>
<p class="big rise" style="font-size:240px;margin-top:80px">9 h 11</p>
<h2 style="font-size:72px;margin-top:40px">de sueño al día, 25 minutos más que en 2009</h2>
<p class="lede">Ningún otro grupo de edad ha ganado tanto sueño. A medianoche de un fin de semana ya duerme la mitad de los jóvenes; en 2009, a la una menos diez.</p>
<div style="flex:1"></div>
<p class="lede" style="font-weight:700">Reportaje completo, con la noche animada: enlace en el primer comentario.</p>
{SRC}
</section>'''
S['cierre']=f'''<section id="cierre" class="dark">
<p class="kick">Del bar al gimnasio</p>
<h2 style="font-size:80px">Salen menos de noche, entrenan más y duermen más</h2>
<p class="lede">La pandemia, el precio de las copas, la caída del alcohol entre los jóvenes y el culto al cuerpo empujan en la misma dirección. Los diarios no dicen cuál pesa más.</p>
<div style="flex:1"></div>
<p class="lede" style="color:#F2F0EA;font-weight:700">El reportaje completo, con la simulación animada de la noche y los diarios: enlace en el primer comentario.</p>
{SRC}
</section>'''
for k,v in S.items(): w(f'slides/{k}.html',v)
print('ok')
