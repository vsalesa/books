from pathlib import Path
from PIL import Image,ImageDraw
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import mm
from reportlab.lib.utils import simpleSplit
from reportlab.lib import colors
from math import sin,cos,pi
import fitz
W,H=148*mm,210*mm
for name,f in [('Serif','LiberationSerif-Regular.ttf'),('Bold','LiberationSerif-Bold.ttf'),('Italic','LiberationSerif-Italic.ttf')]:
 pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/liberation/'+f))
ink=colors.HexColor('#352b23'); soft=colors.HexColor('#71604b'); paper=colors.HexColor('#fbf3e5'); light=colors.HexColor('#f2e3ca')
pdf='CUADERNO_ILUSTRADO_V3_RETOS_DE_ELIAN.pdf'; c=Canvas(pdf,pagesize=(W,H))
c.setTitle('Cuaderno de Elian · Cinco retos ilustrados')
def tx(s,x,y,size=12,font='Serif',mid=False):
 c.setFillColor(ink);c.setFont(font,size);(c.drawCentredString if mid else c.drawString)(x*mm,y*mm,s)
def wrap(s,x,y,maxw=114,size=12,step=5.4):
 for line in simpleSplit(s,'Serif',size,maxw*mm):
  tx(line,x,y,size);y-=step
 return y
def ln(x,y,X,Y,w=1):
 c.setStrokeColor(soft);c.setLineWidth(w);c.line(x*mm,y*mm,X*mm,Y*mm)
def path(seq,fill=None,w=1):
 p=c.beginPath();p.moveTo(seq[0][0]*mm,seq[0][1]*mm)
 for x,y in seq[1:]: p.lineTo(x*mm,y*mm)
 c.setStrokeColor(soft);c.setLineWidth(w)
 if fill:c.setFillColor(fill);p.close()
 c.drawPath(p,stroke=1,fill=bool(fill))
def rect(x,y,w,h,fill=light,r=1.8):
 c.setFillColor(fill);c.setStrokeColor(soft);c.setLineWidth(.7)
 c.roundRect(x*mm,y*mm,w*mm,h*mm,r*mm,fill=1,stroke=1)
def dot(x,y,r=1.4,col=soft):
 c.setFillColor(col);c.circle(x*mm,y*mm,r*mm,stroke=0,fill=1)
def header(n,title,q,art,artw=82,basey=106):
 c.setFillColor(paper);c.rect(0,0,W,H,fill=1,stroke=0)
 tx(f'CUADERNO DE ELIAN  ·  RETO {n}' if n<6 else 'CUADERNO DE ELIAN',16,191,10,'Bold')
 tx(title,16,175,24,'Bold')
 wrap(q,16,163,116,12)
 if art:
  im=Image.open(art+'.png').convert('RGB');im.thumbnail((1040,850));dest=f'{art}_plate.jpg';im.save(dest,quality=90,optimize=True)
  height=artw*im.height/im.width
  c.drawImage(dest,(148-artw)/2*mm,basey*mm,artw*mm,height*mm)
def icon(kind,x,y,k=1):
 if kind=='ola':
  path([(x+k*i,y+k*v) for i,v in [(-4,-.5),(-2,1.3),(0,1.6),(2,-.8),(4,-.8)]],w=1.4)
 elif kind=='hoja':
  path([(x-3*k,y-2*k),(x-2*k,y+2*k),(x+3*k,y+3*k),(x+2*k,y-1*k)],fill=light)
  ln(x-4*k,y-3*k,x+3*k,y+3*k)
 elif kind=='pez':
  path([(x-4*k,y),(x-1*k,y+2*k),(x+2*k,y+1*k),(x+4*k,y+2*k),(x+4*k,y-2*k),(x+2*k,y-k),(x-k,y-2*k)],fill=light)
  dot(x-2*k,y,.35*k)
 elif kind=='sol':
  c.setStrokeColor(soft);c.circle(x*mm,y*mm,2*k*mm,stroke=1,fill=0)
  for j in range(8):
   a=pi*j/4;ln(x+cos(a)*2.6*k,y+sin(a)*2.6*k,x+cos(a)*4*k,y+sin(a)*4*k,.7)
 elif kind=='cuadrado':
  rect(x-2.7*k,y-2.7*k,5.4*k,5.4*k,light,.4)
 elif kind=='taco':
  path([(x-3*k,y-2*k),(x+3*k,y-2*k),(x+2*k,y+2*k),(x-2*k,y+2*k)],fill=light)
 elif kind=='disco':
  c.setStrokeColor(soft);c.setFillColor(light);c.circle(x*mm,y*mm,2.8*k*mm,stroke=1,fill=1)
 elif kind=='carrete':
  path([(x-3*k,y-2.7*k),(x-1.6*k,y),(x-3*k,y+2.7*k),(x+3*k,y+2.7*k),(x+1.6*k,y),(x+3*k,y-2.7*k)],fill=light)
def labels(items,x,y,space=23):
 for i,(name,graphic) in enumerate(items):
  x1=x+space*i;icon(graphic,x1,y,1);tx(name,x1,y-7,10,'Serif',True)
def end():
 c.showPage()
header(1,'Las cuatro marcas','Hay cuatro jarras en fila, con una marca distinta cada una. Usa las cuatro pistas para descubrir sus marcas de izquierda a derecha.','C02',75,110)
for i,k in enumerate('ABCD'):
 x=29+i*30
 pp=c.beginPath(); pp.moveTo((x-5)*mm,85*mm)
 pp.curveTo((x-11)*mm,89*mm,(x-8)*mm,97*mm,(x-3)*mm,99*mm);pp.lineTo((x-3)*mm,102*mm)
 pp.curveTo((x-5)*mm,103*mm,(x+5)*mm,103*mm,(x+3)*mm,102*mm);pp.lineTo((x+3)*mm,99*mm)
 pp.curveTo((x+8)*mm,97*mm,(x+11)*mm,89*mm,(x+5)*mm,85*mm);pp.close()
 c.setFillColor(light);c.setStrokeColor(soft);c.setLineWidth(.9);c.drawPath(pp,fill=1,stroke=1)
 for z in range(5): ln(x-6+.55*z,89+z*.55,x-4+.55*z,88+z*.55,.26)
 tx(k,x,78,11,'Bold',True)
labels([('Ola','ola'),('Pez','pez'),('Hoja','hoja'),('Sol','sol')],29,65,30)
for i,q in enumerate(['El pez está justo a la izquierda de la hoja.','El sol está en un extremo.','La ola está a la izquierda del sol.','La ola no está al lado de la hoja.']): tx(q,21,48-i*6,12)
end()
header(2,'¿Dónde estaba Mara?','Mara miraba de frente al pozo. El árbol de dos troncos le quedaba a la izquierda y la roca a la derecha. ¿En qué punto estaba?','C05',78,110)
P={'A':(29,60),'B':(74,27),'C':(119,60),'D':(74,93)};mx,my=74,60
for k,(x,y) in P.items():
 dx,dy=(mx-x),(my-y); d=(dx*dx+dy*dy)**.5;dx/=d;dy/=d
 ax,ay=x+dx*8,y+dy*8
 ln(x+dx*4,y+dy*4,ax,ay);path([(ax-dx*2-dy*1.1,ay-dy*2+dx*1.1),(ax,ay),(ax-dx*2+dy*1.1,ay-dy*2-dx*1.1)])
 dot(x,y,3.8,light);tx(k,x,y-1.3,11,'Bold',True)
c.setStrokeColor(soft)
c.circle(mx*mm,my*mm,4.7*mm,stroke=1,fill=0);c.circle(mx*mm,my*mm,3.3*mm,stroke=1,fill=0)
tx('Pozo',mx,my-10,10,'Serif',True)
path([(45,72),(47,78),(54,80),(61,75),(59,72)],fill=light);tx('Roca',53,67,10,'Serif',True)
path([(95,71),(95,77),(91,83)],w=2);path([(95,77),(101,83)],w=2);tx('Árbol',96,65,10,'Serif',True)
tx('Las flechas muestran hacia dónde se mira.',74,15,10,'Italic',True)
end()
header(3,'Dos balanzas','En la primera balanza los platos quedan a la misma altura. En la segunda, el plato que baja contiene la pieza más pesada. ¿Qué pesa más, el carrete o el disco?','C08_NINOS',84,105)
def balance(cx,y,lft,rgt,tilt):
 le,re=y+tilt,y-tilt
 path([(cx-6,y-19),(cx,y),(cx+6,y-19)],fill=light)
 ln(cx-23,le,cx+23,re,1.3);dot(cx,y,1.3)
 for side,yy,items in [(cx-23,le,lft),(cx+23,re,rgt)]:
  path([(side,yy),(side-10,yy-12),(side+10,yy-12),(side,yy)])
  for i,t in enumerate(items): icon(t,side+(i-(len(items)-1)/2)*8,yy-8,.85)
balance(74,86,['taco','carrete'],['disco','cuadrado'],0)
balance(74,52,['taco'],['cuadrado'],3)
labels([('Taco','taco'),('Carrete','carrete'),('Disco','disco'),('Cuadrado','cuadrado')],30,25,29)
end()
header(4,'Once minutos','Sales del puerto. Debes pasar por el molino y llegar a la feria en once minutos o menos. El puente está cerrado. ¿Qué camino tomas?','C11',78,110)
nodes={'Puerto':(72,21),'Aljibe':(31,48),'Higuera':(116,48),'Molino':(73,70),'Puente':(34,93),'Feria':(113,93)}
for a,b,w in [('Puerto','Aljibe',3),('Puerto','Higuera',2),('Aljibe','Molino',3),('Higuera','Molino',5),('Molino','Feria',5),('Molino','Puente',1),('Puente','Feria',2)]:
 x,y=nodes[a];X,Y=nodes[b];ln(x,y,X,Y,1.45)
 mx,my=(x+X)/2,(y+Y)/2;dot(mx,my,2.7,paper);tx(str(w),mx,my-1,11,'Bold',True)
for name,(x,y) in nodes.items():
 rect(x-12,y-4,24,8,paper,2)
 tx(name,x,y-1.2,10,'Bold',True)
tx('cerrado',34,101,9,'Italic',True)
tx('Los números de los caminos son minutos.',74,11,10,'Italic',True)
end()
header(5,'El recibo que falta','Había cuatro pedidos y volvieron tres recibos. Cada recibo pertenece a un pedido distinto. Lo que no se lee no cuenta como pista. ¿Qué pedido quedó sin recibo?','C14_NINOS',77,106)
tx('Pedidos del taller',17,99,13,'Bold')
for i,(k,q) in enumerate([('ola',2),('hoja',2),('ola',3),('hoja',3)]):
 x=17+i*29;rect(x,72,25,21);tx('ABCD'[i],x+5,87,11,'Bold')
 icon(k,x+10,78);tx(str(q),x+18,77,13,'Bold')
tx('Recibos que volvieron',17,63,13,'Bold')
for i,(k,q) in enumerate([('hoja',None),(None,3),('hoja',3)]):
 x=19+i*38;path([(x,35),(x+33,35),(x+32,38),(x+34,40),(x+32,43),(x+34,46),(x+32,48),(x+34,51),(x+33,56),(x,56)],fill=paper,w=.8);tx(str(i+1),x+6,50,11,'Bold')
 if k: icon(k,x+12,42)
 else: tx('?',x+12,41,12,'Bold',True)
 if q: tx(str(q),x+25,41,13,'Bold')
 else: tx('?',x+25,41,13,'Bold')
tx('Cada número indica cuántas piezas había en el pedido.',74,19,10,'Italic',True)
end()
header(6,'Soluciones','No pasa nada si tuviste que volver a una pista. Ese es el juego.',None)
ans=[
('Las cuatro marcas','El orden es ola, pez, hoja, sol. El sol debe estar a la derecha porque la ola va antes. Si pez y hoja ocupan A y B, la ola en C tocaría la hoja. Así que pez y hoja van en B y C.'),
('¿Dónde estaba Mara?','En D. Si miras hacia el pozo desde D, el lado izquierdo del dibujo para Mara queda a nuestra derecha. Solo allí queda el árbol a su izquierda y la roca a su derecha.'),
('Dos balanzas','El carrete. En la balanza equilibrada el taco y el carrete pesan lo mismo que el disco y el cuadrado juntos. El taco pesa menos que el cuadrado: el carrete compensa esa diferencia, así que pesa más que el disco.'),
('Once minutos','Puerto, aljibe, molino, feria: 3 + 3 + 5 = 11. Por la higuera son 12. El atajo del puente no vale porque está cerrado.'),
('El recibo que falta','A. El recibo 3 solo puede ser D. Entonces el 1 es B, el único pedido con hoja que queda. El recibo 2 tiene tres piezas, así que es C. No queda recibo para A.')
]
y=152
for i,(t,s) in enumerate(ans,1):
 tx(f'{i}. {t}',17,y,13,'Bold');y=wrap(s,17,y-5.5,114,11.0,4.7)-5
assert y>15,y
end();c.save()
with fitz.open(pdf) as d:
 assert len(d)==6
 for i,p in enumerate(d):
  assert abs(p.rect.width/mm-148)<.01 and abs(p.rect.height/mm-210)<.01
  if i<5: assert len(p.get_image_info())==1
  p.get_pixmap(matrix=fitz.Matrix(.75,.75),alpha=False).save(f'reto{i+1}.png')
sheet=Image.new('RGB',(960,920),'#e1dbd2')
for i in range(6):
 im=Image.open(f'reto{i+1}.png');im.thumbnail((314,450));sheet.paste(im,(i%3*320+(320-im.width)//2,i//3*460))
sheet.save('cuaderno_v3.jpg',quality=90)
