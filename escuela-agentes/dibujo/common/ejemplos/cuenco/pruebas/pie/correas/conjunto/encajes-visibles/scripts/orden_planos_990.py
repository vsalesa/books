"""Diagnostic only; does not create an alternate drawing.
python orden_planos_990.py ORIGINAL.png ESTUDIO_989.png ESTUDIO_990.png OUTPUT_DIR
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates

# Registered global coordinates. Each row gives the candidate points for visible material zones;
# no point is a validated segmentation perimeter. Sample coordinates may differ where the
# material does not occupy the same absolute pixel in the original and the study.
ROWS={
 'A3':((1038,326,1082,360), [('P',(1052,344),(1048,344)),('S',(1066,344),(1060,344)),('L',(1075,344),(1071,344))]),
 'A5':((1041,373,1084,409), [('P',(1055,380),(1055,380)),('S',(1060,388),(1060,388)),('L',(1069,382),(1069,382)),('F',(1062,397),(1062,397))]),
 'B1':((1089,284,1126,325), [('A',(1096,306),(1096,310)),('B',(1112,298),(1112,298)),('S',(1112,311),(1112,311)),('P',(1111,322),(1111,322))]),
 'B4':((1163,334,1218,368), [('L',(1191,342),(1191,342)),('S',(1191,349),(1191,352)),('F',(1195,355),(1195,355)),('R',(1201,362),(1201,362))]),
 'C4':((1249,177,1287,220), [('P',(1257,192),(1257,192)),('S',(1265,192),(1265,192)),('L',(1272,192),(1272,192)),('G',(1285,192),(1285,192))]),
 'D4':((1249,313,1292,349), [('L',(1268,320),(1267,323)),('S',(1268,327),(1267,328)),('F',(1268,331),(1267,332)),('R',(1268,339),(1267,339))]),
 'D5':((1249,262,1283,292), [('P',(1256,276),(1256,276)),('M',(1266,276),(1266,276)),('S',(1273,276),(1273,276)),('L',(1280,277),(1279,277))]),
}
OX,OY=876,175
LUMA=np.array([.213,.715,.072])
COLORS={'P':'#3be5ef','M':'#ffe071','S':'#ff9676','L':'#ace9a0','F':'#c6aeff','R':'#ffffff','G':'#ffffff','A':'#fac0e4','B':'#ace9a0'}
def main(source,old,cur,dest):
 p=Path(dest);p.mkdir(parents=True,exist_ok=True)
 b,n=[Image.open(f).convert('RGB') for f in (old,cur)]
 assert b.size==n.size==(434,259)
 y,x=np.indices((259,434),dtype=float)
 raw=np.asarray(Image.open(source).convert('RGB'))
 m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
 o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
 seq=[o,b,n]; ss=['Original','989','990']
 z=Image.new('RGB',(716,7*155+49),'#f3efe6')
 g=ImageDraw.Draw(z); f=ImageFont.truetype('DejaVuSans.ttf',14); small=ImageFont.truetype('DejaVuSans.ttf',12)
 g.text((8,5),'P skin | M smear | S shadow/turn | L leather | F footbed | R rim | G background | A/B straps',font=small,fill='#222222')
 g.text((8,22),'Points: candidate material samples, not measured boundaries. Median Y of a 3×3 window.',font=small,fill='#222222')
 with (p/'orden_planos_990.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['id','image','sample_role','x','y','Y_median3','Y_range3','Y_median5'])
  for j,(k,(box,items)) in enumerate(ROWS.items()):
   l,t,r,d=box
   for i,(name,im) in enumerate(zip(ss,seq)):
    stampx,stampy=8+236*i,46+155*j
    g.text((stampx,stampy),f'{k}  |  {name}',font=f,fill='#222222')
    crop=im.crop((l-OX,t-OY,r-OX,d-OY)).resize(((r-l)*3,(d-t)*3),Image.Resampling.BICUBIC)
    h=ImageDraw.Draw(crop);a=np.asarray(im)@LUMA
    for j2,(role,ref_pt,test_pt) in enumerate(items):
     px,py=ref_pt if i==0 else test_pt
     x0,y0=(px-l)*3,(py-t)*3
     h.ellipse((x0-4,y0-4,x0+4,y0+4),outline=COLORS[role],width=2)
     h.text((x0-4,y0-15-(j2%2)*5),role,font=small,fill=COLORS[role],stroke_width=1,stroke_fill='#1a2020')
     x,y=px-OX,py-OY
     q=a[y-1:y+2,x-1:x+2];q5=a[y-2:y+3,x-2:x+3]
     w.writerow([k,name,role,px,py,round(float(np.median(q)),1),round(float(np.ptp(q)),1),round(float(np.median(q5)),1)])
    z.paste(crop,(stampx,stampy+23))
 z.save(p/'ORDEN_PLANOS_990.jpg',quality=89)
if __name__=='__main__':main(*sys.argv[1:])
