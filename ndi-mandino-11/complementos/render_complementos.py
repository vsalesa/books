#!/usr/bin/env python3
"""Genera una muestra separada de paratextos A5, nunca sustituye el manuscrito."""
import json,sys,html
from pathlib import Path
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
D=Path(sys.argv[1])
s=json.loads((D/'TEXTOS_COMPLEMENTOS_V1.json').read_text())
for name,file in [('Roman','LiberationSerif-Regular.ttf'),('Bold','LiberationSerif-Bold.ttf'),('Italic','LiberationSerif-Italic.ttf'),('Sans','LiberationSans-Regular.ttf')]:
   font=next(Path('/usr/share/fonts/truetype').glob('liberation*/'+file))
   pdfmetrics.registerFont(TTFont(name,str(font)))
W,H=148*mm,210*mm
ink=HexColor('#3b271f')
c=canvas.Canvas(str(D/'MUESTRA_PAGINAS_EDITORIALES_V1.pdf'),pagesize=(W,H))
c.setTitle('El pequeño gran vendedor | Antes y después del relato')
def page(num,light=False):
   c.setStrokeColor(HexColor('#f2e7d0' if light else '#a59681')); c.setLineWidth(.3)
   c.line(68*mm,11.8*mm,80*mm,11.8*mm)
   c.setFillColor(HexColor('#fff2d6' if light else '#403f3c')); c.setFont('Sans',8)
   c.drawCentredString(W/2,7.8*mm,str(num))
   c.showPage()
def label(s,x,y,font='Sans',size=10, centered=False):
   c.setFont(font,size);c.setFillColor(ink)
   if centered:c.drawCentredString(x*mm,y*mm,s)
   else:c.drawString(x*mm,y*mm,s)
def flow(st,x,w,y,font='Roman',size=11.4,leading=15.2,gap=5.1):
   style=ParagraphStyle('body',fontName=font,fontSize=size,leading=leading,textColor=ink)
   for i in st.split('\n\n'):
       para=Paragraph(html.escape(i).replace('\n','<br/>'),style)
       _,h=para.wrap(w*mm,H)
       para.drawOn(c,x*mm,y*mm-h)
       y-=(h+gap)/mm
   return y
def win(name,x,y,width,height,source=None):
   # Clip at the page or vignette frame; preserve the illustration aspect ratio.
   file=D/name
   with Image.open(file) as im: iw,ih=im.size
   if source is None:source=(0,0,iw,ih)
   left,top,right,bottom=source
   x,y,width,height=[k*mm for k in (x,y,width,height)]
   k=max(width/(right-left),height/(bottom-top))
   X=x+(width-(right-left)*k)/2-left*k
   Y=y+(height-(bottom-top)*k)/2-(ih-bottom)*k
   path=c.beginPath();path.rect(x,y,width,height)
   c.saveState();c.clipPath(path,stroke=0,fill=0)
   c.drawImage(str(file),X,Y,iw*k,ih*k);c.restoreState()
def background():
   name='MATERIAL_DEL_VIAJERO_V1.jpg'
   with Image.open(D/name) as im: iw,ih=im.size
   win(name,0,0,148,210,(int(.04*iw),2,int(.96*iw),int(.158*ih)))
label('EL PEQUEÑO',74,141,'Bold',33,True)
label('GRAN VENDEDOR',74,125,'Bold',33,True)
label(s['subtitle'],74,106,'Italic',12.6,True)
label(s['byline'],74,77,'Sans',11,True)
page(1)
label('Créditos',17,175,'Bold',23)
assert flow(s['credits'],17,112,162)>59
page(2)
label('Dedicatoria · propuesta para el autor',74,128,'Sans',9,True)
assert flow(s['dedication'],29,90,116,'Italic',15,20)>70
page(3)
label('PRÓLOGO',17,187,'Sans',9)
label(s['prologueTitle'],17,173,'Bold',23)
assert flow(s['prologue'],17,114,162,'Roman',11.1,13.4,3.8)>16
page(4)
win('MAPA_DEL_VIAJE_V1.jpg',0,0,148,210)
label('Del puerto a la feria',74,190,'Bold',25,True)
label('Mapa del mundo de la novela · no a escala',74,181,'Sans',9,True)
for name,x,y in [('La feria',34,149),('El molino',104,123),('El aljibe',108,73),('El puerto y el taller',35,38)]:
   label(name,x,y,'Bold',12,True)
page(5,True)
win('MATERIAL_DEL_VIAJERO_V1.jpg',0,0,148,210)
label('Material del viajero',74,190,'Bold',26,True)
label('Cuatro cosas que verás en el camino',74,180,'Sans',9,True)
for title,sub,x,y in [
 ('Tiesto y carbón','Para dibujar un camino.',36,104),
 ('Tablilla y punzón','Para anotar los encargos en cera.',108,104),
 ('Pellejo','Para llevar agua.',36,28),
 ('Cesto con paño','Para que el barro no vaya dando golpes.',108,28)]:
    label(title,x,y,'Bold',14,True)
    label(sub,x,y-6,'Roman',10.1,True)
page(6)
mini='EL_DETECTIVE_DEL_PAN_VINETAS_V1.jpg'
with Image.open(D/mini) as im: iw,ih=im.size
crops=[(8,8,iw//2-5,ih//2-5),(iw//2+5,8,iw-7,ih//2-5),
       (8,ih//2+5,iw//2-5,ih-8),(iw//2+5,ih//2+5,iw-7,ih-8)]
for n in range(2):
   background()
   win(mini,0,139,148,71,crops[2*n])
   win(mini,0,37,148,66,crops[2*n+1])
   label(s['miniTitle'] if n==0 else 'El detective del pan · continuación',12,132,'Bold',15 if n==0 else 11)
   assert flow(s['mini'][2*n],12,124,127.5,'Roman',10.1,11,0)>103
   assert flow(s['mini'][2*n+1],12,124,34.8,'Roman',10.1,11,0)>13
   page(7+n)
label('Colofón',17,170,'Bold',23)
assert flow(s['colophon'],17,112,155)>60
page(9)
c.save()

