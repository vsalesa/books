"""One render from two study rasters; reference supplies comparison only.
python lote_encajes_990.py ORIGINAL.png ESTUDIO_988.png ESTUDIO_989.png OUTPUT_DIR
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates

OX,OY=876,175
L=np.array([.213,.715,.072])
PTS={
 'A3':[(1048,344),(1058,344),(1066,344),(1074,344)],
 'A5':[(1059,384),(1060,388),(1065,394)],
 'B1':[(1106,309),(1112,311),(1115,316)],
 'B4':[(1186,356),(1195,355),(1201,361)],
 'C4':[(1257,192),(1261,192),(1266,192),(1273,192)],
 'D4':[(1261,325),(1261,333),(1270,338)],
 'D5':[(1261,276),(1266,276),(1268,276),(1271,276)]
}
BOX={'A':(135,130,237,233),'B':(210,117,356,200),'C':(335,0,418,78),'D':(360,69,434,177)}
def byte(a):return np.rint(a).clip(0,255).astype('uint8')
def ease(u):
 t=np.clip(u,0,1);return t*t*(3-2*t)
def gate(q,l,r,f):
 return ease((q-l)/f)*ease((r-q)/f)
def s(a,x,y):
 sx,sy=np.broadcast_arrays(x,y)
 return np.stack([map_coordinates(a[...,k],(sy-OY,sx-OX),order=1,mode='nearest') for k in range(3)],-1)
def mix(a,p,w):return a+(p-a)*w[...,None]
def center(q,at,p):
 return PchipInterpolator(at,p)(np.clip(q,at[0],at[-1]))
def raster(key,a,old,x,y):
 if key=='A3':
  lo=center(y,[321,332,344,354,361],[1052,1057,1061,1062,1059])
  rel=x-lo
  # Restore only the previous skin warp; reconstruct from different planes.
  roi=(x>1041)&(x<1071)&(y>317)&(y<358)
  a0=np.where(roi[...,None],old,a)
  skin=s(a0,lo-14+.45*(rel+4),y)
  leather=s(a0,lo+11+.35*rel,y)
  surface=mix(skin,leather,ease((rel+2.6)/5.2))
  shade=.17*np.exp(-((rel-.3)/2.8)**2)
  w=.79*gate(y,321,359,9)*gate(rel,-10,8,4)
  z=mix(a0,surface*(1-shade[...,None]),w)
  return z,roi|(w>0)
 if key=='A5':
  # Two planes: preserve the visible lower rim, shade only the narrow contact hollow.
  line=387.0+.047*(x-1062)**2
  rel=y-line
  w=.57*gate(x,1049,1071,6)*gate(rel,-4.5,4.7,3)
  leather=s(a,x+4,y-8); contact=.76*leather
  return mix(a,contact,w),w>0
 if key=='B1':
  # Short projecting shadow attached to the A/B seam, not a free line on the skin.
  line=308.3+.23*(x-1104)
  rel=y-line
  w=.42*gate(x,1099,1118,4.5)*gate(rel,-.4,6.6,2.4)
  tone=s(a,x+1,y-6)
  z=mix(a,np.minimum(a,tone*.96),w)
  return z,w>0
 if key=='B4':
  line=center(x,[1176,1184,1192,1200,1210],[354.8,357.2,354.1,351.3,349.6])
  rel=y-line
  w=.56*gate(x,1176,1210,7)*gate(rel,.1,9.1,3)
  sole=s(a,x+3.1,y+5.8)
  a1=mix(a,sole,w)
  return a1,w>0
 if key=='C4':
  # Skin-facing side only. Reconstruct revealed skin as a continuation of its existing slope.
  line=center(y,[180,187,194,202,210,217],[1257,1261,1264,1261,1258,1254])
  rel=x-line
  w=.84*gate(y,181,213,6)*ease((line-x+.1)/3)*ease((rel+15)/5)
  skin=s(a,x-9,y-4)
  return mix(a,skin,w),w>0
 if key=='D4':
  line=center(x,[1249,1257,1265,1273,1284],[331.9,330,328.1,326.8,325.7])
  rel=y-line
  w=.48*gate(x,1249,1284,7)*gate(rel,-2.5,4.0,2.4)
  leather=s(a,x+2,y-6)
  return mix(a,np.minimum(a,.83*leather),w),w>0
 if key=='D5':
  # Fit the receiving skin plane from two clean, same-row anchors; end the fill
  # before the contact edge rather than pushing that edge right.
  edge=center(y,[264,269,276,283,288],[1264,1267,1270,1270,1271])
  rel=x-edge
  left=s(a,x*0+1255,y)
  right=s(a,x*0+1262,y-1.6)
  plane=left+np.clip((x-1255)/7,0,1.18)[...,None]*(right-left)
  w=.88*gate(y,265,288,5)*gate(rel,-8,-.4,2.5)
  return mix(a,plane,w),w>0
 raise ValueError(key)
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
 own=np.zeros(a.shape[:2],np.uint8); z=a.copy()
 for i,k in enumerate(PTS,1):
  delta,mask=raster(k,a,v,x,y)
  assert not np.any(mask & (own>0)),k
  own[mask]=i;z[mask]=delta[mask]
 n=byte(z);changed=np.any(n!=a,axis=-1);assert not np.any(changed & (own==0))
 for i,k in enumerate(PTS,1):
  assert np.any(changed&(own==i)),k
  print(k,int(np.count_nonzero(changed&(own==i))))
 raw=np.asarray(Image.open(original).convert('RGB'));u,v=y-OY,x-OX
 m=(237.47354+1.32193154*u+.03077790*v,1222.65518+1.3210791*v-.03008875*u)
 o=np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1)
 O,N=Image.fromarray(o),Image.fromarray(n)
 red=byte(a*.42+146);red[changed]=[223,25,48]
 imgs=[O,B,N,Image.fromarray(red),Image.blend(O,B,.5),Image.blend(O,N,.5)]
 names=['Original','989','990','Red vs 989','Original / 989 (50%)','Original / 990 (50%)']
 for label,box in {'PIE':(0,0,434,259),**BOX}.items():
  panel(imgs,names,box,1 if label=='PIE' else 2,p/f'ENCAJES_990_{label}.jpg')
 N.save(p/'ENCAJES_990_ESTUDIO.png')
 with (p/'medidas_990.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['id','x','y','original_Y','989_Y','990_Y','pixels_changed'])
  for i,(k,ss) in enumerate(PTS.items(),1):
   ct=int(np.count_nonzero(changed&(own==i)))
   for xx,yy in ss:w.writerow([k,xx,yy,*[round(im[yy-OY,xx-OX]@L,1) for im in (o,a,n)],ct])
 print('total',changed.sum())
if __name__=='__main__':main(*sys.argv[1:])
