"""One study render from explicitly drawn material boundaries, not source pixels.
Usage: python lote_planos_991.py ORIGINAL.png ESTUDIO_989.png ESTUDIO_990.png OUTPUT_DIR
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates

OX,OY=876,175
L=np.array([.213,.715,.072])
COL=((80,188,168),(230,105,73),(160,122,222)) # receiving plane / turn / leather
PROBES={
 'A3': [('P',1048,344),('S',1060,344),('L',1071,344)],
 'B1': [('A',1096,310),('B',1112,298),('S',1112,311),('P',1111,322)],
 'B4': [('L',1191,342),('S',1191,352),('F',1195,355),('R',1201,362)],
 'C4': [('P',1257,192),('S',1265,192),('L',1272,192),('G',1285,192)],
 'D4': [('L',1267,323),('S',1267,328),('F',1267,332),('R',1267,339)],
 'D5': [('P',1256,276),('M',1266,276),('S',1273,276)]
}
BOX={'A':(155,146,224,190),'B':(211,106,354,197),'C':(363,0,418,47),'D':(360,120,433,176)}
def ease(p):
 t=np.clip(p,0,1);return t*t*(3-2*t)
def gate(q,l,r,f):
 return ease((q-l)/f)*ease((r-q)/f)
def center(q,at,p):
 return PchipInterpolator(at,p)(np.clip(q,at[0],at[-1]))
def s(a,x,y):
 sx,sy=np.broadcast_arrays(x,y)
 return np.stack([map_coordinates(a[...,k],(sy-OY,sx-OX),order=1,mode='nearest') for k in range(3)],-1)
def byte(a):return np.rint(a).clip(0,255).astype('uint8')
def bump(r,w):return np.exp(-((r/w)**2))
def mass(a,edge,prox,strength):
 return a+(prox-a)*edge[...,None]*strength
def shape(key,a,p,x,y):
 #Each weight is calculated from independent geometry; adjacent planes share a boundary.
 z=a.copy()
 if key=='A3':
  edge=center(y,[321,328,336,344,351,358,364],[1054,1057,1060,1062,1063,1063,1061]);r=x-edge
  w=gate(y,321,364,8)*gate(r,-12,10,3)
  skin=s(a,edge-15+.40*r,y)
  hide=s(a,edge+13+.43*r,y)
  shadow=.75*s(a,edge+11,y-1.6)
  rs=ease((-r-.15)/3.3); lh=ease((r-.4)/3.8); sh=np.maximum(0,1-rs-lh)
  z=mass(a,w,rs[...,None]*skin+sh[...,None]*shadow+lh[...,None]*hide,.83)
 elif key=='B1':
  edge=center(x,[1097,1102,1107,1112,1118,1124],[306.2,307.4,308.9,310.1,310.9,312.9]);r=y-edge
  w=gate(x,1098,1125,5)*gate(r,-7,8,2.7)
  leather=s(a,x+1,y-6)
  skin=s(a,x+2,y+7.5)
  shadow=leather*.76
  rs=ease((r-.25)/4.3);lh=ease((-r-.1)/3.4);sh=np.maximum(0,1-rs-lh)
  # terminate B at A (left gate), keeping A's own tangent unpainted.
  z=mass(a,w,rs[...,None]*skin+sh[...,None]*shadow+lh[...,None]*leather,.87)
 elif key=='B4':
  edge=center(x,[1176,1184,1190,1197,1203,1210],[354,355.8,354,351.6,349.7,348.6]);r=y-edge
  w=gate(x,1176,1210,6)*gate(r,0,11,3.8)
  leather=s(a,x,y-5.8)
  # sample the receiving footbed left of the tip, not the oversmoothed band beneath it
  footbed=s(a,x-18,y-2.7)
  rs=ease((r-.8)/4.6);lh=np.zeros_like(rs); sh=1-rs
  z=mass(a,w,rs[...,None]*footbed+sh[...,None]*(leather*.82),.79)
 elif key=='C4':
  ed=center(y,[181,188,195,202,209,215],[1258,1262,1264,1262,1259,1257]);r=x-ed
  w=gate(y,181,215,7)*gate(r,-10,11,4)
  skin=s(a,x-12,y-2.5)
  # Preserve the shape as two faces: inward-facing turn and lit external face.
  leather=s(p,ed+7+.18*r,y); light=s(a,x-22,y+1.5)
  facing=.64*leather+.36*light
  rs=ease((-r-.55)/4);lh=ease((r-1.0)/4);sh=np.maximum(0,1-rs-lh)
  z=mass(a,w,rs[...,None]*skin+sh[...,None]*leather*.73+lh[...,None]*facing,.88)
 elif key=='D4':
  ed=center(x,[1249,1258,1266,1274,1283],[330,329.4,328.5,327.2,324.9]);r=y-ed
  w=gate(x,1249,1283,6)*gate(r,.0,8.0,2.8)
  # Paint only between the contact and the cane. Keep the existing bright rim under it.
  footbed=s(a,x-8,y+3.1)
  leather=s(a,x+2,y-5.0)
  rs=ease((r-.8)/3.0);lh=np.zeros_like(rs);sh=1-rs
  z=mass(a,w,rs[...,None]*footbed+sh[...,None]*(leather*.83),.73)
 else:raise KeyError(key)
 assert np.allclose(rs+sh+lh,1)
 return z,w,np.stack([rs,sh,lh],-1)
def panel(seq,names,box,scale,out):
 a,b,c,d=box
 w,h=(c-a)*scale,(d-b)*scale
 z=Image.new('RGB',(3*(w+8),2*(h+26)),'#f3efe6')
 g=ImageDraw.Draw(z);f=ImageFont.truetype('DejaVuSans.ttf',14)
 for i,(p,name) in enumerate(zip(seq,names)):
  x,y=i%3*(w+8),i//3*(h+26);g.text((x+4,y+2),name,font=f,fill='#232323')
  z.paste(p.crop(box).resize((w,h),Image.Resampling.BICUBIC),(x+4,y+22))
 z.save(out,quality=88)
def main(original,old,base,dest):
 p=Path(dest);p.mkdir(parents=True,exist_ok=True)
 B=Image.open(base).convert('RGB'); a=np.asarray(B,float); v=np.asarray(Image.open(old).convert('RGB'),float)
 assert a.shape==(259,434,3) and v.shape==a.shape
 y,x=np.indices(a.shape[:2],dtype=float);y+=OY;x+=OX
 own=np.zeros(a.shape[:2],np.uint8); z=a.copy(); msk=a*.34+160
 for i,k in enumerate(list(PROBES)[:-1],1):
  delta,w,planes=shape(k,a,v,x,y)
  take=w>0
  assert not np.any(take & (own>0)),k
  own[take]=i;z[take]=delta[take];msk[take]=(planes@np.array(COL))[take]
 n=byte(z);changed=np.any(n!=a,axis=-1);assert not np.any(changed & (own==0))
 for i,k in enumerate(list(PROBES)[:-1],1):
  assert np.any(changed&(own==i)),k
  print(k,int(np.count_nonzero(changed&(own==i))))
 assert not np.any(changed&(x>=1249)&(x<=1284)&(y>=262)&(y<=292))
 raw=np.asarray(Image.open(original).convert('RGB'));u,v=y-OY,x-OX
 m=(237.47354+1.32193154*u+.03077790*v,1222.65518+1.3210791*v-.03008875*u)
 o=np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1)
 O,N=Image.fromarray(o),Image.fromarray(n)
 red=byte(a*.42+146);red[changed]=[223,25,48]
 imgs=[O,B,N,Image.fromarray(red),Image.blend(O,N,.5),Image.fromarray(byte(msk))]
 names=['Original','990','991','Red vs 990','Orig. / 991 50%','Masks']
 for label,box in {'PIE':(0,0,434,259),**BOX}.items():
  panel(imgs,names,box,1 if label=='PIE' else 2,p/f'PLANOS_991_{label}.jpg')
 N.save(p/'PLANOS_991_ESTUDIO.png')
 with (p/'medidas_991.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['id','plane','x','y','990_med3','991_med3','990_med5','991_med5','pixels_changed'])
  for i,(k,ss) in enumerate(PROBES.items(),1):
   ct=int(np.count_nonzero(changed&(own==i)))
   for role,xx,yy in ss:
    x0,y0=xx-OX,yy-OY
    values=[round(float(np.median(im[y0-h:y0+h+1,x0-h:x0+h+1]@L)),1) for h in (1,2) for im in (a,n)]
    w.writerow([k,role,xx,yy,*values,ct])
 print('total',changed.sum())
if __name__=='__main__':main(*sys.argv[1:])
