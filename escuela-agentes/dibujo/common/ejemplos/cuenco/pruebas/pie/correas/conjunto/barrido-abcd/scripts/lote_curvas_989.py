"""One study render, independent visible boundaries only.
python lote_curvas_989.py ORIGINAL.png ESTUDIO_987.png ESTUDIO_988.png OUTPUT_DIR
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d, map_coordinates

OX, OY = 876, 175
LUMA = np.array([.213,.715,.072])
# axis of displacement, fixed-anchor coordinates, measured track on 988,
# trial displacement (pixels), half width of support, edge-gradient sign
S = {
 'A1':('y',[949,959,968,977,986,997],[314,311,309,306,304,303],[0,-2.8,-3.3,-1.7,-2.1,0],7,1),
 'A3':('x',[318,326,336,346,351,358],[1052,1057,1060,1055,1055,1055],[0,1.3,1.9,3.8,2.4,0],10,-1),
 'A4':('x',[328,337,347,357,367,377],[1105,1108,1112,1113,1112,1109],[0,2.7,4.0,3.4,2.0,0],10,1),
 'B3':('y',[1128,1135,1143,1151,1157],[316,319,322,326,330],[0,.8,2.6,2.9,0],7,1),
 'B4':('y',[1190,1195,1201,1207,1211],[356,355,355,355,354],[0,-2.3,-3.9,-4.1,0],9,1),
 'C1':('y',[1153,1162,1172,1182,1192,1202,1210],[185,190,192,196,198,203,205],[0,-1.4,.8,2.6,2.7,1.5,0],7,-1),
 'C2':('y',[1164,1172,1182,1192,1202,1212],[213,216,220,225,228,231],[0,2.8,3.4,2.7,2.9,0],7,1),
 'C4':('y',[1259,1263,1268,1273,1278],[183,182,181,185,194],[0,0,2.9,2.8,0],8,-1),
 'D2':('x',[252,258,265,272,279,286,293,298],[1279,1282,1285,1287,1289,1291,1293,1294],[0,.8,2.8,4.0,4.2,3.1,1.5,0],11,1),
}
BOX={'A':(65,68,263,225),'B':(225,91,344,195),'C':(270,0,422,81),'D':(357,55,434,167)}
def ease(p):
 t=np.clip(p,0,1);return t*t*(3-2*t)
def field(key,x,y):
 axis,stations,track,shift,width,_=S[key]
 t,v=(x,y) if axis=='y' else (y,x)
 q=np.clip(t,stations[0],stations[-1])
 c=PchipInterpolator(stations,track)(q)
 offset=PchipInterpolator(stations,shift)(q)
 return axis,offset*ease(1-abs(v-c)/width)
def byte(a):return np.rint(a).clip(0,255).astype('uint8')
def panel(sequence,names,box,scale,out):
 a,b,c,d=box
 w,h=(c-a)*scale,(d-b)*scale
 z=Image.new('RGB',(3*(w+8),2*(h+26)),'#f3efe6')
 g=ImageDraw.Draw(z);f=ImageFont.truetype('DejaVuSans.ttf',14)
 for i,(p,name) in enumerate(zip(sequence,names)):
  x,y=i%3*(w+8),i//3*(h+26)
  g.text((x+4,y+2),name,font=f,fill='#232323')
  z.paste(p.crop(box).resize((w,h),Image.Resampling.BICUBIC),(x+4,y+22))
 z.save(out,quality=88)
def main(original,prev,base,dest):
 p=Path(dest);p.mkdir(parents=True,exist_ok=True)
 B=Image.open(base).convert('RGB'); a=np.asarray(B,float)
 prev=np.asarray(Image.open(prev).convert('RGB'))
 assert a.shape==(259,434,3) and prev.shape==a.shape
 y,x=np.indices(a.shape[:2],dtype=float);y+=OY;x+=OX
 yy,xx=y.copy(),x.copy()
 own=np.zeros(a.shape[:2],np.uint8)
 for i,key in enumerate(S,1):
  axis,delta=field(key,x,y);mask=abs(delta)>1e-8
  assert not np.any(mask & (own>0)), key
  own[mask]=i
  if axis=='x':xx-=delta
  else:yy-=delta
 z=np.stack([map_coordinates(a[...,k],(yy-OY,xx-OX),order=1,mode='nearest') for k in range(3)],-1)
 restore=np.any(prev!=a,axis=-1)&(x>=1108)&(x<=1121)&(y>=309)&(y<=316)
 assert restore.sum()==28 and not np.any(restore & (own>0))
 z[restore]=prev[restore]
 n=byte(z);changed=np.any(n!=a,axis=-1);assert not np.any(changed & (own==0) & ~restore)
 assert not np.any(changed & (x>=1258) & (x<=1268) & (y>=265) & (y<=289))
 for i,k in enumerate(S,1):assert np.any(changed&(own==i)),k
 raw=np.asarray(Image.open(original).convert('RGB'))
 u,v=y-OY,x-OX
 m=(237.47354+1.32193154*u+.03077790*v,1222.65518+1.3210791*v-.03008875*u)
 o=np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1)
 O,N=Image.fromarray(o),Image.fromarray(n)
 red=byte(a*.42+146);red[changed]=[223,25,48]
 imgs=[O,B,N,Image.fromarray(red),Image.blend(O,B,.5),Image.blend(O,N,.5)]
 names=['Original','988','989','Red vs 988','Original / 988 (50%)','Original / 989 (50%)']
 for label,box in {'PIE':(0,0,434,259),**BOX}.items():
  panel(imgs,names,box,1 if label=='PIE' else 2,p/f'CORREAS_989_{label}.jpg')
 N.save(p/'CORREAS_989_ESTUDIO.png')
 def read(im,axis,at,near,sg):
  q=np.arange(near-7,near+9,dtype=int)
  if (axis=='x' and not(OX<=q[0] and q[-1]<OX+434)) or (axis=='y' and not(OY<=q[0] and q[-1]<OY+259)):
   return ''
  lum=im@LUMA
  patch=lum[at-OY-1:at-OY+2,q-OX] if axis=='x' else lum[q-OY,at-OX-1:at-OX+2]
  g=gaussian_filter1d(patch.mean(0 if axis=='x' else 1),1.25,order=1)*sg
  j=np.argmax(g[1:-1])+1
  return int(q[j]) if g[j]>4 else ''
 with (p/'medidas_989.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['id','axis','station','original_candidate','988_candidate','989_candidate','pixels_changed'])
  for i,(k,(axis,stations,track,_,_,sg)) in enumerate(S.items(),1):
   ct=int(np.count_nonzero(changed&(own==i)));print(k,ct)
   for at,near in zip(stations[1:-1],track[1:-1]):
    w.writerow([k,axis,at,*[read(im,axis,at,near,sg) for im in (o,a,n)],ct])
  w.writerow(['B1','rollback','','','','',28])
 print('total',changed.sum())
if __name__=='__main__':main(*sys.argv[1:])
