"""Study visible big/second toe planes and their seat. Reference pixels are only for diagnostics."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator
base,source,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
im=Image.open(base).convert('RGB'); a=np.asarray(im,float)
raw=np.asarray(Image.open(source).convert('RGB')); y,x=np.indices(a.shape[:2],dtype=float);X=x+876;Y=y+175; W=np.array([.213,.715,.072])
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],-1)
def s(z):
 z=np.clip(z,0,1);return z*z*(3-2*z)
def c(points):
 xx,yy=np.asarray(points).T
 return PchipInterpolator(xx,yy)(np.clip(X,xx[0],xx[-1]))
def g(xx,yy,sx,sy):
 return np.exp(-.5*((X-xx)/sx)**2-.5*((Y-yy)/sy)**2)
def side(points):
 yy,xx=np.array(points).T
 return PchipInterpolator(yy,xx)(np.clip(Y,yy[0],yy[-1]))
left=side([(342,1029),(350,1024),(360,1019),(369,1008),(377,1003),(385,1001),(391,1007)])
rail=c([(972,385),(980,388),(990,388),(1001,384),(1008,387),(1017,389),(1026,389),(1036,386),(1043,381),(1049,379),(1055,380)])
cut=side([(338,1041),(348,1048),(359,1051),(371,1054),(379,1057),(391,1058)])
rng=np.random.default_rng(945); n=rng.normal(size=X.shape)
grain=2*n+12*gaussian_filter(n,.6)+20*gaussian_filter(n,(1.6,2.4))
def nail(xx,yy,w,h,ang,Q):
 dx=X-xx;dy=Y-yy
 u=(np.cos(ang)*dx+np.sin(ang)*dy)/w
 v=(-np.sin(ang)*dx+np.cos(ang)*dy)/h
 D=np.sqrt(abs(u+.10*v*v)**3+abs(v+.14*u)**2.4)
 inside=s((1.10-D)/.18)
 barb=np.exp(-((D-1.10)/.17)**2)
 free=np.exp(-((v-.67-.12*u)/.21)**2)*s((1-abs(u))/.34)*inside
 return inside*(164+13*np.exp(-((u+.3)**2+v*v))*Q+grain*.38)+0,inside,free,barb
params=[(.65,.62,.65,.82,.57),(.82,.83,.96,1.10,.83),(.97,1.01,1.10,.92,.89),(1.0,1.06,1.1,1.07,1.0),(.93,.88,1.0,1.0,.90),(.88,.97,1.0,1.04,.34)]
def draw(p):
 arc,depth,bone,tip,gr=p
 top=s((Y-345)/13); preserve=s((cut-X-.2)/3.3)
 foot=rail+arc*(3.25*g(1022,389,14,10)+1.55*g(984,388,10,7))+.22*np.sin(X*.46)
 scope=top*preserve*s((X-969)/9)
 selfshadow=(21+5*g(1020,390,16,10))*np.exp(-.5*((Y-foot+2.9)/2.8)**2)
 selfshadow+=24*np.exp(-((X-left+.45)/3.0)**2)*s((Y-354)/10)
 selfshadow+=9*g(1048,375,7,9)
 # Restore two pale planes, lateral compression and skin grain, then wrap ink-like
 # transverse marks round each knuckle instead of reusing identical diagonal dashes.
 face=163+10*g(1019,374,12,8)+15*g(990,371,9,13)-depth*selfshadow+gr*grain
 for xx,yy,sgn,l in [(1025,365,.35,4.7),(1026,362,.40,4.0),(1021,369,.29,5.2),(990,362,-.13,3.8),(992,358,-.15,4.3)]:
  dx=X-xx; er=Y-yy-sgn*dx-.05*dx**2
  face+=bone*np.exp(-(dx/l)**4)*(6*np.exp(-((er+1.14)/.81)**2)-15*np.exp(-(er/.82)**2))
 for xx,yy,ww,hh,angle in [(1017.8,380.5,6.45*tip,4.55,.29),(981.8,377.7,5.53*tip,4.10,.16)]:
  col,inside,free,edge=nail(xx,yy,ww,hh,angle,tip)
  face=face*(1-inside)+col+(14*free-8*edge)*bone
 if gr<.5:
  face+=12*g(1017,373,13,10)+11*g(985,375,7,10)
  face-=21*np.exp(-((X-left-.15)/2.05)**2)*s((Y-357)/19)*s((foot-Y+1)/2.2)
 toe=scope*s((foot-Y+1.55)/2.65)*s((Y-352)/16)*s((1057-X)/6)
 # Paint short cast shadow on the receiving bed only; under-toe shadow is a distinct layer.
 cast=np.exp(-((Y-foot-(1.4 if gr<.5 else 2.0))/(2.65+1.1*g(1012,390,12,7)))**2)
 cast*=s((Y-foot+.3)/2.35)*scope
 point=g(1005,392.6,4.2,2.0)*scope*s((Y-foot)/3)
 nearby=s((398-Y)/4.3)
 z=a-(depth*((54 if gr<.5 else 39)*cast+20*point)*nearby)[...,None]*np.array([.95,1,1.04])
 rgb=face[...,None]+np.array([6.7,2.1,-7.3])
 z=z*(1-toe[...,None])+rgb*toe[...,None]
 mask=(scope>0)&(Y<398)
 z=np.where(mask[...,None],np.uint8(np.clip(z+.5,0,255)),np.uint8(a))
 assert np.array_equal(z[~mask],a[~mask])
 assert np.array_equal(z[X>=1058],a[X>=1058])
 return z
versions=[draw(p) for p in params]; z=versions[-1]; rz=Image.fromarray(z); rr=Image.fromarray(np.uint8(ref))
diff=np.max(abs(z.astype(float)-a),axis=-1);red=z.copy(); m=diff>=6;red[m]=(red[m]*.30+np.array([251,32,28])*.70).astype('uint8')
def panel(items,labels,box,scale,ncols):
 w=(box[2]-box[0])*scale;h=(box[3]-box[1])*scale
 o=Image.new('RGB',(ncols*w,((len(items)+ncols-1)//ncols)*(h+21)),'#f8f2eb')
 for i,(pic,title) in enumerate(zip(items,labels)):
  xx=(i%ncols)*w;yy=(i//ncols)*(h+21)
  ImageDraw.Draw(o).text((xx+7,yy+5),title,fill='#38291f')
  o.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(xx,yy+21))
 return o
p='PIE_F1_F2_DOS_APOYOS';crop=(78,158,198,231);full=(0,0,434,259)
rz.save(out/f'{p}_ESTUDIO.png')
panel([rr,im,rz,Image.fromarray(red)],['Original','941','947','Rojo / diff vs 941'],crop,4,2).save(out/f'{p}_MICRORRECORTES.png')
panel([rr,im,rz,Image.blend(rr,rz,.5)],['Original','941','947','Original / 947 (50%)'],full,1,2).save(out/f'{p}_COTEJO.jpg',quality=95)
for b,scale,sfx in [(crop,3,'SERIE'),(full,1,'SERIE_PIE')]:
 panel([rr,im]+[Image.fromarray(q) for q in versions],['Original','941','942','943','944','945','946','947'],b,scale,3).save(out/f'{p}_{sfx}.jpg',quality=93)
for label,xx,yy in [('frente F1',1024,383),('contacto F1',1024,391),('contacto F2',988,391),('cuero control',1071,364),('plantilla control',1049,396)]:
 mask=(abs(X-xx)<2.5)&(abs(Y-yy)<2.5)
 print(label,[round(float(np.median(v[mask]@W)),1) for v in (a,ref,z)])
print('diff',int((diff>0).sum()),int(m.sum()))
