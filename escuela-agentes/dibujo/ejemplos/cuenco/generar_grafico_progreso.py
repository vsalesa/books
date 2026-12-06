#!/usr/bin/env python3
"""Genera el PNG a partir de las filas del tablero, sin puntuaciones duplicadas."""
import argparse
import hashlib
import re
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin

ROW=re.compile(r'^\|\s*([A-Z][A-Za-z0-9]+)\s*\|\s*(.*?)\s*\|\s*([0-4]/4|—)\s*\|')
BG={"0":"#833935","1":"#a54b47","2":"#dfac62","3":"#3f7b76","4":"#28573e","—":"#77747f"}
def parse(src):
    groups=[];ids=set();scores=Counter()
    for line in src.splitlines():
        if line.startswith("## "):groups.append((line[3:].strip(),[]))
        m=ROW.match(line)
        if not m:continue
        if not groups:raise ValueError("Fila sin encabezado")
        name,_,level=m.groups();level=level[0]
        if name in ids:raise ValueError(f"ID repetido: {name}")
        ids.add(name);groups[-1][1].append((name,level));scores[level]+=1
    groups=[g for g in groups if g[1]]
    if not groups:raise ValueError("No hay detalles legibles en el tablero")
    stated=re.search(r'\*\*(\d+) detalles registrados',src)
    if stated and int(stated[1])!=len(ids):raise ValueError("El total escrito no coincide con las filas")
    for n in range(5):
        row=re.search(rf'^\| {n}/4 \| .*? \| (\d+) \|$',src,re.M)
        if row and int(row[1])!=scores[str(n)]:raise ValueError(f"El total de {n}/4 no coincide con las filas")
    return groups,scores

def draw(src):
    groups,scores=parse(src)
    N=sum(scores.values());good=scores["3"]+scores["4"]
    w=1480;ins=50;h=430+len(groups)*91
    im=Image.new("RGB",(w,h),"#f9f5ef");d=ImageDraw.Draw(im)
    f=lambda n,b=False:ImageFont.truetype("DejaVuSans"+("-Bold" if b else "")+".ttf",n)
    tt=lambda k:"#2d2119" if k=="2" else "#fffaf4"
    ink="#272627";muted="#565355"
    d.text((ins,32),"ESTUDIO DEL CUENCO   /   TABLERO DE CALIDAD",font=f(21,True),fill="#755943")
    d.text((ins,74),"Correspondencia con el original",font=f(52,True),fill=ink)
    d.text((ins,150),f"{N} detalles · {good} con correspondencia suficiente · {scores['4']} en 4/4",font=f(26),fill=muted)
    categories=[("0","No se distingue"),("1","Lejos"),("2","Parcial"),("3","Suficiente"),("4","Meta"),("—","Sin nota")]
    y=212
    for j,(k,label) in enumerate(categories):
        x=ins+j*229
        d.rounded_rectangle((x,y,x+205,y+90),radius=12,fill=BG[k])
        d.text((x+15,y+9),f"{k if k=='—' else k+'/4'}   ·   {scores[k]}",font=f(24,True),fill=tt(k))
        d.text((x+15,y+54),label,font=f(17),fill=tt(k))
    d.text((ins,326),"DESPIECE POR ZONA",font=f(21,True),fill=ink)
    d.text((468,326),"Cada ficha muestra ID y nota; el tablero conserva criterio y evidencia.",font=f(19),fill=muted)
    for i,(group,rows) in enumerate(groups):
        y=371+i*91
        d.rounded_rectangle((ins,y,w-ins,y+72),radius=10,fill="#efe7da" if i%2==0 else "#f2ebe2")
        d.text((ins+15,y+21),group,font=f(22,True),fill=ink)
        x0=468;gap=10;bw=min(85,(w-ins-14-x0-(len(rows)-1)*gap)//len(rows))
        if bw<45:raise ValueError("Demasiadas fichas en un grupo; dividirlo")
        for j,(name,level) in enumerate(rows):
            x=x0+j*(bw+gap)
            d.rounded_rectangle((x,y+8,x+bw,y+63),radius=8,fill=BG[level])
            d.text((x+8,y+12),name,font=f(15,True),fill=tt(level))
            d.text((x+8,y+32),level if level=="—" else level+"/4",font=f(16),fill=tt(level))
    y=380+len(groups)*91
    d.text((ins,y),"Meta: 4/4 por detalle aplicable. Ensayado no significa aprobado. Sin promedios que oculten pendientes.",font=f(19),fill=muted)
    return im

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tablero",type=Path,default=Path(__file__).with_name("TABLERO_DE_PROGRESO.md"))
    p.add_argument("--out",type=Path,default=Path(__file__).with_name("ESTADO_PROGRESO_CUENCO.png"))
    a=p.parse_args();source=a.tablero.read_text()
    m=PngImagePlugin.PngInfo();m.add_text("tablero_sha256",hashlib.sha256(source.encode()).hexdigest())
    draw(source).save(a.out,optimize=True,pnginfo=m)
    print(dict(parse(source)[1]))
