#!/usr/bin/env python3
"""Observation sheet only. This never renders or modifies illustration layers."""
import argparse
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

ROWS=[
 ("A · Piedra del fondo","Hombro asimétrico; cara más oscura a la derecha y apoyo corto a la izquierda.",
  (100,142,540,435),(68,109,365,301)),
 ("B · Pliegue y borde bajo la suela","Junto a la suela, la lana se comprime; fuera del apoyo vuelve a subir.",
  (1080,505,1740,831),(774,374,1305,626)),
 ("C · Trama y flecos delanteros","Los flecos salen en grupos desiguales; unos descansan y otros cruzan sobre ellos.",
  (24,548,644,817),(47,379,520,605)),
 ("D · Pedregal en el borde derecho","Guijarros dispersos en grupos, con caras claras y contactos cortos; no punteado parejo.",
  (1360,575,1815,837),(1027,421,1317,625)),
]
def make(reference,study):
    out=Image.new("RGB",(1510,1720),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((24,16),"Antes de pintar · cuadrícula y recortes de observación",font=ff(31),fill="#322a22")
    for x,label,image in ((24,"Original · referencia",reference),(765,"Nuestro montaje · punto de partida",study)):
        d.text((x,65),label,font=ff(22),fill="#3e342a")
        sm=image.convert("RGB");sm.thumbnail((700,365))
        y=105
        out.paste(sm,(x,y))
        # The grid is a reading guide on each complete frame. It never enters the art.
        overlay=Image.new("RGBA",sm.size,(0,0,0,0))
        v=ImageDraw.Draw(overlay)
        for k in range(1,8):
            gx=round(k*sm.width/8);v.line((gx,0,gx,sm.height),fill=(43,42,37,93),width=1)
        for k in range(1,4):
            gy=round(k*sm.height/4);v.line((0,gy,sm.width,gy),fill=(43,42,37,93),width=1)
        out.paste(overlay,(x,y),overlay)
    for i,(label,remark,a,b) in enumerate(ROWS):
        y=485+i*301
        d.text((24,y),label,font=ff(22),fill="#3e342a")
        d.text((24,y+31),remark,font=ff(17),fill="#51463b")
        for x,image,box in ((24,reference,a),(765,study,b)):
            crop=image.crop(box).convert("RGB")
            crop.thumbnail((700,228))
            out.paste(crop,(x,y+61))
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference",type=Path);parser.add_argument("study",type=Path);parser.add_argument("output",type=Path)
    a=parser.parse_args()
    with Image.open(a.reference) as ref, Image.open(a.study) as study:
        make(ref,study).save(a.output,quality=94,optimize=True)
if __name__=="__main__":
    main()
