"""One selective study composite + independent material-sample chart.
python conservar_encajes_992.py ORIGINAL.png ESTUDIO_990.png ESTUDIO_991.png OUTPUT_DIR
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
from lote_planos_991 import shape, panel, OX, OY, L, byte

# Sample windows are candidates, not an approved source for repainting. Names are relative
# across the same material; correspondence between images is explicitly checked by the reader.
DONORS={
 'A3': ((1032,329,1076,361), [(1043,342,'P1'),(1049,350,'P2'),(1068,344,'C')]),
 'B4': ((1136,330,1215,370), [(1156,349,'F1'),(1164,353,'F2'),(1195,355,'F3'),(1200,361,'R')]),
 'D4': ((1245,316,1294,351), [(1267,332,'F1'),(1275,330,'F2'),(1266,339,'R'),(1264,324,'C')]),
}
FONT='DejaVuSans.ttf'
COL={'F1':'#94f4d0','F2':'#85eabf','F3':'#78ceba','P1':'#7aeaf5','P2':'#81d6e0','C':'#d6a5ff','R':'#ffffff'}
def main(source,base,trial,out):
 p=Path(out);p.mkdir(parents=True,exist_ok=True)
 B,T=[Image.open(f).convert('RGB') for f in (base,trial)];a=np.asarray(B);b=np.asarray(T)
 assert a.shape==b.shape==(259,434,3)
 y,x=np.indices((259,434),dtype=float)
 diff=np.any(a!=b,axis=-1); owner=np.zeros_like(diff,dtype=np.uint8)
 for i,k in enumerate(['A3','B1','B4','C4','D4'],1):
  _,w,_=shape(k,a.astype(float),a.astype(float),x+OX,y+OY)
  assert not np.any(w[owner>0]>0),k
  owner[w>0]=i
 assert not np.any(diff & (owner==0))
 take=diff & np.isin(owner,[1,3,5]);z=b.copy();z[take]=a[take]
 assert np.array_equal(a[owner==1],z[owner==1])
 assert np.array_equal(a[owner==3],z[owner==3])
 assert np.array_equal(a[owner==5],z[owner==5])
 for i in [2,4]:assert np.array_equal(b[owner==i],z[owner==i])
 assert int(take.sum())==838+325+227
 assert int(np.any(a!=z,axis=-1).sum())==355+647
 assert np.array_equal(z[87:118,373:409],a[87:118,373:409]) # D5
 raw=np.asarray(Image.open(source).convert('RGB'))
 m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
 o=np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1)
 O,Z=Image.fromarray(o),Image.fromarray(z)
 red=byte(a*.42+146);red[take]=[223,25,48]
 panel([O,T,Z,Image.fromarray(red),Image.blend(O,Z,.5),B],
       ['Original','991','992','Red vs 991','Original / 992 (50%)','990 baseline'],
       (0,0,434,259),1,p/'ENCAJES_992_PIE.jpg')
 Z.save(p/'ENCAJES_992_ESTUDIO.png')
 w,h=516,435
 c=Image.new('RGB',(w,h),'#f3efe6');d=ImageDraw.Draw(c); font=ImageFont.truetype(FONT,14); tiny=ImageFont.truetype(FONT,11)
 d.text((8,5),'P skin | C leather | F candidate footbed | R sole rim | 3x3 and 5x5 sample windows',font=font,fill='#222222')
 with (p/'muestras_receptoras_992.csv').open('w',newline='') as fp:
  wr=csv.writer(fp);wr.writerow(['id','image','sample_role','x','y','Y_median3','Y_range3','Y_median5','Y_range5'])
  for j,(k,(box,pts)) in enumerate(DONORS.items()):
   l,t,r,bot=box
   for i,(tag,im) in enumerate([('Original',O),('992',Z)]):
    yp=26+136*j;xp=8+i*255;d.text((xp,yp),k+' | '+tag,font=font,fill='#222222')
    crop=im.crop((l-OX,t-OY,r-OX,bot-OY)).resize(((r-l)*3,(bot-t)*3),Image.Resampling.BICUBIC)
    h2=ImageDraw.Draw(crop);u=np.asarray(im)@L
    for px,py,role in pts:
     xx,yy=(px-l)*3,(py-t)*3
     h2.rectangle((xx-4,yy-4,xx+4,yy+4),outline=COL[role])
     h2.text((xx+5,yy-7),role,font=tiny,fill=COL[role],stroke_width=1,stroke_fill='#111111')
     vx,vy=px-OX,py-OY
     q=u[vy-1:vy+2,vx-1:vx+2];q5=u[vy-2:vy+3,vx-2:vx+3]
     wr.writerow([k,tag,role,px,py,*[round(float(z),1) for z in (np.median(q),np.ptp(q),np.median(q5),np.ptp(q5))]])
    c.paste(crop,(xp,yp+17))
 c.save(p/'MUESTRAS_RECEPTORAS_992.jpg',quality=90)
 print('Restored v991 -> v990 by ID:',{k:int(np.count_nonzero(diff&(owner==i))) for k,i in [('A3',1),('B4',3),('D4',5)]})
 print('Restored',take.sum(),'retained vs 990',np.any(a!=z,axis=-1).sum())
if __name__=='__main__':main(*sys.argv[1:])
