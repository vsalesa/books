#!/usr/bin/env python3
"""Paired observation crops only. Never samples pixels into production art."""
import argparse
from PIL import Image,ImageDraw,ImageFont
ZONES=[
("C1 · disco superior",(719,201,1018,345),(546,172,724,260)),
("C2 · canto y lazada",(614,240,1021,381),(490,192,741,284)),
("C3 · cuerpo izquierdo",(544,322,868,611),(404,264,638,459)),
("C4 · cuerpo derecho y boca",(854,308,1219,683),(617,250,884,505)),
("R1 · cuerda sobre manta",(94,396,726,725),(61,323,535,517)),
("M1 · fondo, cresta y valle",(429,96,1168,317),(312,66,883,239)),
("M2 · paño delantero y flecos",(16,590,908,861),(17,453,686,640)),
("M3 · bajo la suela",(1183,522,1710,786),(852,383,1272,591)),
("P1 · piedra trasera",(99,145,537,427),(85,119,342,274)),
("P2 · piedra delantera",(1220,617,1520,808),(872,483,1077,599)),
("F1 · dedos y tiras",(1230,264,1720,632),(883,185,1264,445)),
("F2 · talón y tobillo",(1480,170,1780,544),(1128,115,1318,373)),
("G · suelo y gravilla",(1510,623,1819,850),(1133,462,1319,635))]
if __name__=="__main__":
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("reference");p.add_argument("working");p.add_argument("out");a=p.parse_args()
 src=[Image.open(a.reference).convert("RGB"),Image.open(a.working).convert("RGB")]
 board=Image.new("RGB",(1500,1980),"#faf7f1");d=ImageDraw.Draw(board)
 f=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
 d.text((22,12),"Mapa de zonas · original y estado de estudio",font=f(34),fill="#382c22")
 for i,z in enumerate(ZONES):
  x=22+(i%2)*740;y=78+(i//2)*270
  d.text((x,y),z[0],font=f(22),fill="#382c22")
  for j,im in enumerate(src):
   xx=x+j*355;c=im.crop(z[j+1]);ww=min(342,round(197*c.width/c.height))
   d.text((xx,y+31),("Original","Estudio")[j],font=f(15),fill="#55483a")
   board.paste(c.resize((ww,round(ww*c.height/c.width)),Image.Resampling.LANCZOS),(xx,y+53))
 board.save(a.out,quality=94,optimize=True)
