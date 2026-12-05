#!/usr/bin/env python3
"""Portada A5 y prueba KDP. Ejemplo: python render_cubierta.py . --pages 180 --paper white"""
import argparse,json
from pathlib import Path
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm,inch
from reportlab.lib.colors import HexColor, CMYKColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
p=argparse.ArgumentParser()
p.add_argument('folder')
p.add_argument('--pages',type=int,default=180)
p.add_argument('--paper',choices=['white','cream','color','groundwood'],default='white')
p.add_argument('--trim-width-mm',type=float,default=148)
p.add_argument('--trim-height-mm',type=float,default=210)
o=p.parse_args()
assert o.pages>=24 and o.pages%2==0
d=Path(o.folder)
for label,name in [('Roman','LiberationSerif-Regular.ttf'),('Bold','LiberationSerif-Bold.ttf'),('Sans','LiberationSans-Regular.ttf')]:
   font=next(Path('/usr/share/fonts/truetype').glob('liberation*/'+name))
   pdfmetrics.registerFont(TTFont(label,str(font)))
title='El pequeño gran vendedor'; author='Víctor Salesa Sanz'
headline='Elian dibuja caminos que nunca ha recorrido.'
blurb=[
'Cuando por fin lo dejan salir del puerto, no lleva un mapa de verdad. Lleva un trozo de jarra con una raya de carbón. Mara lleva las cuentas. Entre los dos, un encargo pequeño que alguien espera al otro lado de las colinas.',
'Pero un camino puede romperse. Y hay cosas que cuestan más que subir una cuesta: decir lo que has hecho cuando quedaría tan bien contar otra cosa.',
'Una aventura de caminos, promesas y barro.'
]
art=d/'ARTE_CUBIERTA_V1.jpg'
with Image.open(art) as im:
   iw,ih=im.size
   im.convert('CMYK').save(d/'_prueba_cmyk.jpg',quality=95)
W,H=o.trim_width_mm*mm,o.trim_height_mm*mm
bleed=.125*inch
sp=o.pages*{'white':.002252,'cream':.0025,'color':.002347,'groundwood':.00235}[o.paper]*inch
fullW=2*W+sp+2*bleed
fullH=H+2*bleed
scale=max(fullW/iw,fullH/ih)
bx=(fullW-iw*scale)/2
by=(fullH-ih*scale)/2
front_x=bleed+W+sp
def fit_width(line,font,max_w,preferred):
   return min(preferred,max_w/pdfmetrics.stringWidth(line,font,1))
def draw_front(c,panelW,panelH,x=0,y=0,cmyk=False):
   dark=CMYKColor(.79,.45,.39,.41) if cmyk else HexColor('#153d44')
   c.setFillColor(dark)
   for line,base,size in [('El pequeño',.866,46),('gran vendedor',.779,53)]:
     fs=fit_width(line,'Bold',panelW-18*mm,size)
     c.setFont('Bold',fs)
     c.drawCentredString(x+panelW/2,y+panelH*base,line)
   c.setFont('Sans',11.4)
   c.drawCentredString(x+panelW/2,y+panelH*.707,author)
c=canvas.Canvas(str(d/'PORTADA_FRONTAL_A5_V1.pdf'),pagesize=(W,H),initialFontName='Roman')
c.setTitle(title+' | Portada frontal A5')
c.drawImage(str(art),bx-front_x,by-bleed,iw*scale,ih*scale)
draw_front(c,W,H)
c.save()
c=canvas.Canvas(str(d/f'CUBIERTA_KDP_PRUEBA_{o.pages}P_V1.pdf'),pagesize=(fullW,fullH),initialFontName='Roman')
c.setTitle(title+f' | Prueba de cubierta KDP, {o.pages} páginas')
c.drawImage(str(d/'_prueba_cmyk.jpg'),bx,by,iw*scale,ih*scale)
draw_front(c,W,H,front_x,bleed,True)
x=bleed+17*mm
top=bleed+H-29*mm
maxw=W-36*mm
def para(s,font,size,lead,y):
   par=Paragraph(s,ParagraphStyle('copy',fontName=font,textColor=CMYKColor(.72,.49,.5,.5),fontSize=size,leading=lead))
   _,ph=par.wrap(maxw,H)
   par.drawOn(c,x,y-ph)
   return y-ph
top=para(headline,'Bold',23,25,top)-6*mm
for j,s in enumerate(blurb):
   top=para(s,'Roman' if j<2 else 'Bold',13.5,17.4,top)-(4*mm if j<2 else 0)
assert top>bleed+H*.47
if o.pages>79:
   c.saveState()
   c.translate(bleed+W+sp/2,bleed+H-20*mm)
   c.rotate(-90)
   c.setFont('Bold',min(10.3,sp-2*.0625*inch-1))
   c.setFillColor(CMYKColor(.76,.49,.45,.52))
   c.drawString(0,-2.8,title)
   c.restoreState()
c.save()
result={'pages_provisional':o.pages,'paper':o.paper,'trim_mm':[W/mm,H/mm],
        'bleed_mm':bleed/mm,'spine_mm':sp/mm,'cover_mm':[fullW/mm,fullH/mm],
        'native_art_px':[iw,ih],'native_art_effective_ppi':round(inch/scale,1),
        'status':'prueba grafica; no publicar'}
(d/'CONTROL_CUBIERTA_V1.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
