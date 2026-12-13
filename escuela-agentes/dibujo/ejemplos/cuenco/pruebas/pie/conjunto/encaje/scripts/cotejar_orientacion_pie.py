"""Lámina de diagnóstico, sin modificar ni componer píxeles en el dibujo.
Uso: python cotejar_orientacion_pie.py ORIGINAL.png MONTAJE.ora SALIDA.jpg
Coordenadas de escena normalizadas a 1320x646, no anclas anatómicas reusables.
"""
import sys
from io import BytesIO
from zipfile import ZipFile
from PIL import Image, ImageDraw, ImageFont

ref, ora, out = sys.argv[1:]
with ZipFile(ora) as z:
    base = Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
assert base.size == (1320, 646)
original = Image.open(ref).convert('RGB').resize(base.size, Image.Resampling.LANCZOS)
p = Image.new('RGB', (1020, 665), '#f5eee4')
d = ImageDraw.Draw(p)
font = '/usr/share/fonts/truetype/dejavu/DejaVuSans'
bold = lambda n: ImageFont.truetype(font+'-Bold.ttf', n)
reg = lambda n: ImageFont.truetype(font+'.ttf', n)
def txt(x,y,t,f,c='#302621'): d.text((x,y),t,font=f,fill=c)
txt(26,18,'Orientación del pie y apoyo',bold(28))
txt(26,55,'Mismo recorte de escena en ambos dibujos. Rótulos diagnósticos; no son máscaras.',reg(17))
for i,(im,nom) in enumerate(((original,'Original'),(base,'Montaje actual'))):
    x=26+i*493
    txt(x,92,nom,bold(22))
    p.paste(im.crop((870,167,1300,437)).resize((473,297),Image.Resampling.LANCZOS),(x,126))
    txt(x,434,'Puntas ampliadas ×2',bold(17))
    region=(884,321,1084,411)
    p.paste(im.crop(region).resize((400,180), Image.Resampling.LANCZOS),(x+34,461))
    for j,(cx,cy) in enumerate(((918,350),(1027,381)) if i==0 else ((911,349),(1007,382))):
        color=('#86440b','#1c5452')[j]
        xx=x+34+2*(cx-region[0]); yy=461+2*(cy-region[1])
        d.ellipse((xx-12,yy-12,xx+12,yy+12),outline=color,width=3)
        d.rounded_rectangle((xx-10,yy-35,xx+10,yy-13),radius=4,fill='#f5eee4')
        txt(xx-5,yy-34,str(j+1),bold(15),color)
p2=Image.new('RGB',(1020,727),'#f5eee4');p2.paste(p,(0,0));d=ImageDraw.Draw(p2)
txt(26,658,'1 · Dedo gordo: extremo candidato. No hay un apoyo equivalente verificable.',bold(17),'#86440b')
txt(26,685,'2 · Dedo pequeño: extremo señalado por Víctor. No usarlo para editar F1.',bold(17),'#1c5452')
p2.save(out,quality=86,optimize=True)
