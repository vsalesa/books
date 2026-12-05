#!/usr/bin/env python3
"""Append the illustrated Pistas del viaje section: BASE.pdf ART_DIR OUTPUT.pdf."""
from pathlib import Path
import fitz, io, json, hashlib, sys, itertools
from PIL import Image, ImageOps
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

base, art, dest=map(Path,sys.argv[1:4])
for key,file in [('Text','LiberationSerif-Regular.ttf'),('Em','LiberationSerif-Bold.ttf'),('UI','LiberationSans-Regular.ttf')]:
    pdfmetrics.registerFont(TTFont(key,'/usr/share/fonts/truetype/liberation/'+file))
pdfmetrics.registerFontFamily('Text',normal='Text',bold='Em',italic='Text',boldItalic='Em')
W,H=148*mm,210*mm; M=17*mm; C=W-2*M
dark=HexColor('#24211e'); soft=HexColor('#49453f'); fine=HexColor('#bbb4a8'); pale=HexColor('#f2efe9')
style={sz:ParagraphStyle(str(sz),fontName='Text',fontSize=sz,leading=sz*1.25,textColor=dark) for sz in (11,11.5,12,14)}
style[14].alignment=1
buf=io.BytesIO()
c=canvas.Canvas(buf,pagesize=(W,H),pageCompression=1)
d=fitz.open(base); n=len(d); toc=d.get_toc(); outline={}
assert n>=15 and 'camino de verdad hacia arriba' in ' '.join(d[-1].get_text().split())
plates={}
def page(key,kicker,title,i,outline_name=None):
    if key not in plates:
        im=ImageOps.fit(Image.open(art/(key+'.jpg')).convert('L'),(1480,2100),Image.Resampling.LANCZOS)
        bf=io.BytesIO();im.save(bf,'JPEG',quality=84,optimize=True)
        plates[key]=ImageReader(io.BytesIO(bf.getvalue()))
    c.drawImage(plates[key],0,0,W,H)
    outline[outline_name or title]=n+i
    c.setFont('UI',9.5); c.setFillColor(soft);c.drawCentredString(W/2,H-33,kicker)
    c.setFont('Em',25); c.setFillColor(dark);c.drawCentredString(W/2,H-62,title)
def para(s,y,sz=12,x=M,w=C):
    p=Paragraph(s,style[sz]);_,height=p.wrap(w,H)
    assert y+height < H-15*mm,(y,height,s)
    p.drawOn(c,x,H-y-height)
    return y+height
def line(y):
    c.setStrokeColor(fine);c.setLineWidth(.55);c.line(M,H-y,W-M,H-y)
def end(i):
    c.setFillColor(soft);c.setFont('UI',8);c.drawCentredString(W/2,7.8*mm,str(n+i));c.showPage()

page('map','CUADERNO DE ELIAN  ·  EXTRA DEL LIBRO','Pistas del viaje',1)
para('Tres juegos para mirar dos veces, probar una idea y descubrir qué encaja.',302,14,55,W-110)
line(362)
para('<b>01</b>   La jarra que sí llega<br/><b>02</b>   Tres turnos en el taller<br/><b>03</b>   Las dos caras del mapa',384,14,50,W-100)
para('Los dos primeros son acertijos. En el tercero no hay una frase obligatoria: busca qué detalles apoyan tu respuesta.',478,12,60,W-120)
end(1)

page('jar','PISTAS DEL VIAJE  ·  RETO 01','La jarra que sí llega',2)
y=para('El muchacho lleva agua y una estera. Su jarra debe medir <b>5 dedos de ancho como máximo</b>, pesar <b>7 pesas o menos con agua</b> y permitir que <b>toda la mano entre en el asa</b>.',283)+7
rows=[('Jarra','Ancho','Con agua','Mano en el asa'),('Alta','5 dedos','8 pesas','Sí'),('De los peces','7 dedos','6 pesas','Sí'),('Baja y lisa','5 dedos','7 pesas','Sí'),('Redonda','4 dedos','5 pesas','No')]
for i,row in enumerate(rows):
    c.setFillColor(pale);c.setStrokeColor(fine);c.setLineWidth(.35)
    c.rect(M,H-y-19,C,19,fill=1,stroke=1)
    c.setFillColor(dark);c.setFont('UI' if not i else 'Text',9.5 if not i else 11)
    for dx,t in zip((6,89,158,228),row):c.drawString(M+dx,H-y-13,t)
    y+=19
y=para('<b>¿Cuál puede llevar?</b> Descarta las otras tres, cada una por una razón distinta.',y+10)
para('<b>Segunda vuelta.</b> Si deja la estera en el puesto y puede llevar la jarra con las dos manos, ¿cuál más podría usar? El hueco y el peso máximo no cambian.',y+9,11)
end(2)

page('work','PISTAS DEL VIAJE  ·  RETO 02','Tres turnos en el taller',3)
y=para('Hoy hay tres tareas: <b>revisar las asas</b>, <b>pesar la harina</b> y <b>enrollar la cuerda</b>. Elian, Mara y Daro hacen una cada uno. Hay una persona y una tarea en cada turno: primero, segundo y tercero.',252)
for line0 in ['<b>1.</b> Revisaron las asas justo antes de pesar la harina.','<b>2.</b> Elian trabajó antes que Mara.','<b>3.</b> Daro enrolló la cuerda.','<b>4.</b> Daro no trabajó en el primer turno.']:
    y=para(line0,y+5)
y=para('<b>¿Quién hizo cada tarea y en qué turno?</b>',y+12)
c.setFillColor(soft);c.setFont('UI',9.5)
for i,label in enumerate(['PRIMERO','SEGUNDO','TERCERO']):
    cx=M+(i+.5)*(C/3);c.drawCentredString(cx,H-y-19,label)
    c.setStrokeColor(fine);c.line(cx-43,H-y-36,cx+43,H-y-36)
para('<b>Segunda vuelta.</b> Si borras la cuarta pista, ¿puedes encontrar otro orden que encaje?',y+48,11)
end(3)

page('map','PISTAS DEL VIAJE  ·  RETO 03','Las dos caras del mapa',4)
y=296
for t in [
'<b>La jarra.</b> Elian se queda con su jarra de los peces. El muchacho prueba otra con agua y se marcha llevándola él mismo.',
'<b>El cuadro.</b> En el molino, Elian podría marcar el bulto como entregado. No lo hace: se lo lleva y más tarde cuenta lo que faltó.',
'<b>El barro.</b> Una cara del mapa muestra el camino que imaginó; la otra, el que hicieron. Elian no borra el primero y deja el segundo hacia arriba.']:
    y=para(t,y+4,11.5)
line(y+8)
for t in ['<b>1.</b> ¿En qué dos tarjetas decide Elian no dar algo por hecho? ¿Qué comprueba o qué se niega a afirmar?',
'<b>2.</b> Si quitas la tarjeta del cuadro, ¿qué decisión ya no puedes relacionar con el gesto final?',
'<b>3.</b> ¿Por qué crees que Elian deja ese lado del mapa hacia arriba? Defiende tu idea con dos tarjetas.']:
    y=para(t,y+11)
end(4)

page('work','CUADERNO DE ELIAN  ·  UNA AYUDA','Pistas de rescate',5)
y=para('<b>01 · La jarra.</b> Tacha primero la que no cabe. Las que quedan también tienen que poder levantarse llenas y agarrarse con una mano.',258)
y=para('<b>02 · Los turnos.</b> Dibuja tres rayas. Escribe «asas» y «harina» juntas, sin dejar una raya libre entre ellas. Prueba los dos sitios posibles.',y+21)
y=para('<b>03 · El mapa.</b> ¿Qué podía hacer Elian para que una decisión pareciera más fácil? ¿Qué hizo en lugar de eso?',y+21)
para('Da la vuelta a la página cuando quieras comprobar tus respuestas.',y+24,11)
end(5)

page('map','CUADERNO DE ELIAN  ·  COMPRUEBA TUS IDEAS','Soluciones',6,'Soluciones de Pistas del viaje')
y=para('<b>01 · La baja y lisa.</b> Mide 5 dedos, pesa 7 con agua y le cabe la mano por el asa. La de los peces no cabe; la alta pesa demasiado; la redonda solo se puede llevar con las dos manos. Si deja la estera, la redonda también sirve.',300)
y=para('<b>02 · Elian revisa las asas; Mara pesa la harina; Daro enrolla la cuerda.</b> Asas y harina van seguidas, así que Daro no puede ir en medio. Tampoco va primero; va tercero. Elian va antes que Mara. Si quitas la cuarta pista, Daro puede ir primero y los otros dos en el mismo orden.',y+14)
para('<b>03 · Una lectura posible.</b> Elian prueba la jarra antes de venderla y no marca una entrega que no ha hecho. Sin la tarjeta del cuadro, se perdería esa segunda decisión. «Porque es el camino que hicieron» ya es una respuesta válida. También puedes defender que prefiere recordar el viaje con sus errores. Lo importante es qué tarjetas te hicieron pensarlo.',y+14,11.5)
end(6)

# Recheck uniqueness and whether each clue contributes to the solution.
j=[(5,8,1),(7,6,1),(5,7,1),(4,5,0)]
jr=[lambda z:z[0]<=5,lambda z:z[1]<=7,lambda z:z[2]]
assert [i for i,z in enumerate(j) if all(f(z) for f in jr)]==[2]
assert [sum(all(f(z) for i,f in enumerate(jr) if i!=k) for z in j) for k in range(3)]==[2,2,2]
ps=list(itertools.permutations(range(3)))
worlds=[(E,M,D,A,H,C) for E,M,D in ps for A,H,C in ps]
rr=[lambda s:s[3]+1==s[4],lambda s:s[0]<s[1],lambda s:s[2]==s[5],lambda s:s[2]!=0]
assert [s for s in worlds if all(f(s) for f in rr)]==[(0,1,2,0,1,2)]
assert [sum(all(f(s) for i,f in enumerate(rr) if i!=k) for s in worlds) for k in range(4)]==[4,2,4,2]

c.save(); tail=fitz.open(stream=buf.getvalue(),filetype='pdf')
assert len(tail)==6
d.insert_pdf(tail)
d.set_toc(toc+[[1,'Pistas del viaje · Cuaderno de Elian',n+1]]+[[2,key,v] for key,v in list(outline.items())[1:]])
meta=d.metadata;meta.update(title='El pequeño gran vendedor · V5.14 con Cuaderno de Elian',subject='Novela A5 y sección ilustrada Pistas del viaje')
d.set_metadata(meta);d.save(dest,garbage=4,deflate=True);d.close()
with fitz.open(base) as old,fitz.open(dest) as new:
    assert len(new)==n+6
    def imgs(p): return [(m['digest'],m['bbox']) for m in p.get_image_info(hashes=True)]
    assert all(o.rect==p.rect and o.get_text()==p.get_text() and imgs(o)==imgs(p) for o,p in zip(old,new))
    assert new.get_toc()[:len(toc)]==toc
    for i,pg in enumerate(list(new)[n:]):
        assert abs(pg.rect.width-W)<.01 and abs(pg.rect.height-H)<.01
        assert len(imgs(pg))==1 and max(abs(a-b) for a,b in zip(imgs(pg)[0][1],(0,0,W,H)))<.02
        words=pg.get_text('words')
        fol=[w for w in words if w[4]==str(n+i+1) and w[1]>H-13*mm]
        assert len(fol)==1 and abs((fol[0][0]+fol[0][2])/2-W/2)<.1
        assert max(w[2] for w in words)<W-12*mm
        pg.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(dest.parent/f'page-{n+i+1}.png')
    for pg,k in zip(list(new)[n+1:n+4],['¿Cuál','¿Quién','¿Por qué']):
        assert k.lower() in pg.get_text().lower()
    assert 'Soluciones' in new[-1].get_text() and 'Soluciones' not in new[-3].get_text()
    for part in (1,n):
        assert old[part-1].get_pixmap().samples==new[part-1].get_pixmap().samples
    print(json.dumps({'story_end':n,'pages':len(new),'extra':outline,'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),'bytes':dest.stat().st_size},ensure_ascii=False))
