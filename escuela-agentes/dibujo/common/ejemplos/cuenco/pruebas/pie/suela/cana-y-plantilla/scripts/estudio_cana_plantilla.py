"""Reconstruct the footbed-to-woven-sidewall transition without resampling the reference into paint."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator
base,source,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
im=Image.open(base).convert('RGB'); a=np.asarray(im,float)
raw=np.asarray(Image.open(source).convert('RGB'))
y,x=np.indices(a.shape[:2],dtype=float);X=x+876;Y=y+175; W=np.array([.213,.715,.072])
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],-1)
def s(z):
 z=np.clip(z,0,1);return z*z*(3-2*z)
def c(points):
 xx,yy=np.asarray(points).T
 return PchipInterpolator(xx,yy)(np.clip(X,xx[0],xx[-1]))
def g(xx,yy,sx,sy):
 return np.exp(-.5*((X-xx)/sx)**2-.5*((Y-yy)/sy)**2)
# Existing study extent; these are paint-plan curves, not measured original borders.
top=c([(945,395),(970,396),(1000,395),(1030,391),(1050,387),(1070,383),
       (1090,378),(1110,371),(1130,365),(1150,360),(1170,362),(1190,357),(1210,351),(1225,345)])
ridge=c([(945,409),(970,409),(1000,406),(1030,401),(1050,396),(1070,391),
         (1090,384),(1110,378),(1130,372),(1150,365),(1170,366),(1190,361),(1210,354),(1225,349)])
outer=c([(945,427),(970,428),(1000,427),(1030,419),(1050,412),(1070,404),
         (1090,398),(1110,391),(1130,385),(1150,378),(1170,377),(1190,371),(1210,365),(1225,358)])
rng=np.random.default_rng(931); noise=rng.normal(size=X.shape)
fine=1.5*noise+10*gaussian_filter(noise,.62); broad=gaussian_filter(noise,(1.9,3.8))*37
U=X+.16*(Y-ridge); V=(Y-ridge)
waves=.56*np.sin(U*.19)+.68*np.sin(U*.071+1)+.26*np.sin(U*.46)
def weave(pitch,size):
 # Three stacks, different weave orientation and spacing; irregular interlacing
 # and shadow just beneath each lifted short fibre, rather than a repeating edge line.
 v=(V+waves)*size
 face=np.zeros_like(X); rng=np.random.default_rng(173)
 for layer in range(3):
  xc=944.0; center=(1.5+3.8*layer)*size
  while xc<1227:
   xc+=rng.uniform(3.1,7.8)*pitch
   yc=center+rng.uniform(-1.3,1.3)
   span=rng.uniform(2.4,6.1)*pitch
   d=U-xc; h=v-yc-(.26 if layer in (0,2) else -.34)*d-.045*d*d*np.sign(layer-1)
   core=np.exp(-(d/span)**4)*s((span+1.2-abs(d))/1.8)
   lit=np.exp(-(h/rng.uniform(.49,.85))**2)
   dark=np.exp(-((h-1.11)/rng.uniform(.61,.92))**2)
   face+=core*(rng.uniform(6,23)*lit-rng.uniform(7,22)*dark)
 return face
def draw(p):
 body,opening,G,thick,minedge=p
 weft=weave(thick,1.0)*G
 alphaX=s((X-950)/36)*s((1224-X)/23)
 protect=(1-.92*g(1181,349,12,5))*(1-.68*g(1094,369,10,5))
 topA=alphaX*s((Y-top-.1)/2.8)*s((ridge+1.5-Y)/4.3)*protect
 sideA=alphaX*s((Y-ridge+.8)/2.1)*s((outer-Y-.15)/2.7)
 sideA*=s((Y-top)/2.9)
 z=a.copy()
 shelf=152+7*g(1027,390,19,7)-21*g(1100,375,20,7)-22*g(1162,361,23,9)
 shelf+=opening*(5*g(1063,385,22,6)+7*g(1199,354,15,4))
 shelf+=fine*1.1+broad*.57
 # One intermittent highlight on the turn; dark contact remains above the ridge.
 crown=(8+9*g(1051,396,47,10)+.9*broad+3.4*np.sin(X*.29))*np.exp(-.5*((V+.95+waves)/1.50)**2)
 thickness=np.maximum(3,outer-ridge)
 face=148-24*s((Y-ridge)/thickness)-minedge*21*s((Y-outer+5)/4)
 face+=body*crown+weft+fine+broad*.55
 face-=10*g(1175,366,24,7)
 face+=4.8*np.exp(-((V-5.0+waves)/4.7)**2)*np.sin(X*.11+.9)
 # Soften transitions without borrowing the contact shadow or original silhouette.
 if G>1.17:
  # Narrow tied crossings follow the turn. Larger shadows stem from individual
  # bundles; keep the wide light on the footbed rather than a continuous rim.
  face+=12*g(1063,392,25,7)-16*g(1006,416,28,5)
  for xx, amp in [(975,.70),(986,1.0),(1006,1.10),(1021,.65),(1029,1.0),(1051,.9),
                  (1061,1.),(1071,1.3),(1091,1.0),(1104,.75),(1114,1.1),(1131,.72),
                  (1147,1.0),(1167,.9),(1177,.7),(1192,.8),(1206,.9)]:
   dx=X-xx
   rib=V-(.46+(.22*np.sin(xx)))*dx-1.6-.064*dx*dx
   core=np.exp(-(dx/(2.2+amp))**4)
   face+=amp*core*(24*np.exp(-(rib/.78)**2)-19*np.exp(-((rib-1.65)/.95)**2))
  face+=9*np.exp(-((V-5-waves)/2.9)**2)*(.2+.8*g(1055,397,49,11))
 rgb=np.array([6.7,2.1,-7.3])
 z=z*(1-topA[...,None])+(shelf[...,None]+rgb)*topA[...,None]
 z=z*(1-sideA[...,None])+(face[...,None]+rgb)*sideA[...,None]
 mask=(alphaX>0)&(Y>top)&(Y<outer)
 z=np.where(mask[...,None],np.uint8(np.clip(z+.5,0,255)),np.uint8(a))
 assert np.array_equal(z[~mask],a[~mask])
 assert np.array_equal(z[Y<=top],a[Y<=top])
 return z
params=[(.93,.8,.55,.81,.76),(.74,.8,.96,1.06,.94),(.54,1.,1.16,1.25,1.1),(.75,1.2,.92,1.18,.92),(.5,1.2,1.16,1.04,.98),(.64,1.16,1.18,1.04,.98)]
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
p='PIE_CANA_Y_PLANTILLA';crop=(79,166,352,257);full=(0,0,434,259)
rz.save(out/f'{p}_ESTUDIO.png')
panel([rr,im,rz,Image.fromarray(red)],['Original','929','935','Rojo / diff vs 929'],crop,2,2).save(out/f'{p}_MICRORRECORTES.png')
panel([rr,im,rz,Image.blend(rr,rz,.5)],['Original','929','935','Original / 935 (50%)'],full,1,2).save(out/f'{p}_COTEJO.jpg',quality=95)
for b,scale,sfx in [(crop,2,'SERIE'),(full,1,'SERIE_PIE')]:
 panel([rr,im]+[Image.fromarray(q) for q in versions],['Original','929','930','931','932','933','934','935'],b,scale,3).save(out/f'{p}_{sfx}.jpg',quality=93)
for label,xx,yy in [('frente',1003,414),('centro',1064,399),('bajo B',1169,372),('cuna',1179,352),('cuero B',1153,311)]:
 mask=(abs(X-xx)<2.5)&(abs(Y-yy)<2.5)
 print(label,[round(float(np.median(v[mask]@W)),1) for v in (a,ref,z)])
print('diff',int((diff>0).sum()),int(m.sum()))
