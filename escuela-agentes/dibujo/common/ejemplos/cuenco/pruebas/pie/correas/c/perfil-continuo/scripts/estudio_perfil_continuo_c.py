"""Shape of strap C; never sample reference pixels for painting."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.optimize import brentq
base,source,out=map(Path,sys.argv[1:4]); out.mkdir(parents=True,exist_ok=True)
img=Image.open(base).convert('RGB'); a=np.asarray(img,float)
raw=np.asarray(Image.open(source).convert('RGB'))
y,x=np.indices((259,434),dtype=float); X=x+876; Y=y+175
coords=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],coords,order=1) for k in range(3)],-1)
def s(z):
 z=np.clip(z,0,1);return z*z*(3-2*z)
def c(points):
 xx,yy=np.asarray(points).T
 return PchipInterpolator(xx,yy)(np.clip(X,xx[0],xx[-1]))
def g(xx,yy,sx,sy):
 return np.exp(-.5*((X-xx)/sx)**2-.5*((Y-yy)/sy)**2)
oldh=c([(1140,178),(1150,182),(1160,186),(1175,193),(1188,198),(1200,201),(1210,205),(1220,210),(1233,214),(1240,216)])
oldl=c([(1140,201),(1150,205),(1160,210),(1175,213),(1188,219),(1200,225),(1210,228),(1220,232),(1233,232),(1240,229)])
newh=c([(1140,178),(1150,183),(1160,190),(1175,196),(1188,200),(1200,206),(1210,209),(1220,214),(1233,216),(1240,217)])
newl=c([(1140,204),(1150,209),(1160,213),(1175,218),(1188,224),(1200,228),(1210,232),(1220,236),(1233,236),(1240,231)])
rng=np.random.default_rng(952);n=rng.normal(size=X.shape)
grain=1.6*n+13*gaussian_filter(n,.63)+24*gaussian_filter(n,(1.6,2.4))
W=np.array([.213,.715,.072])
def sample(yy,xx):
 return np.stack([map_coordinates(a[...,k],[yy-175,xx-876],order=1,mode='nearest') for k in range(3)],-1)
def paint(amount,fold,detail):
 h=oldh+(newh-oldh)*amount+.38*np.sin(.25*X+.8)
 l=oldl+(newl-oldl)*amount+.58*np.sin(.29*X)
 fade=s((X-1139)/11)*s((1240-X)/11)
 q=(Y-h)/np.maximum(l-h,1)
 patch=sample(oldh+np.clip(q,.086,.89)*(oldl-oldh),X)
 skin=sample(np.minimum(oldh-3.1,h-2)-(.41*np.maximum(oldh-Y,0)),X+1.9)
 skin+=((.26*grain-.42*(Y-oldh)))[...,None]
 erase=fade*s((Y-oldh+2.6)/3.4)*s((h-Y+.5)/2.4)
 if detail>1.17:
  # Recover the skin continuously rather than leaving a residual old outline.
  erase=fade*s((Y-oldh+6.6)/4.3)*s((h-Y+1.6)/2.3)
  skin=sample(np.minimum(oldh-5.8,h-3.0)-(.25*np.maximum(oldh-Y,0)),X+2.4)
  skin+=((.11*grain-.41*(Y-oldh)))[...,None]
 out=a*(1-erase[...,None])+skin*erase[...,None]
 face=142+11*g(1162,203,19,7)-9*g(1204,217,14,9)
 face+=15*np.exp(-((q-.38-.09*np.sin(.1*X))/.27)**2)*(1-.68*g(1227,223,12,10))
 face-=fold*(24*np.exp(-((q-.91)/.14)**2)+10*g(1226,232,18,8)*s((q-.42)/.55))
 if detail>1.17:
  face-=20*g(1163,199,22,12)+14*g(1206,218,20,13)+19*g(1229,225,12,9)
  face+=10*g(1191,217,8,4)*s((.65-q)/.29)
  face-=6*np.exp(-((q-.84)/.10)**2)
 face+=detail*grain
 for xx in [1153,1164,1174,1181,1192,1203,1208,1216,1223,1228,1232]:
  j=xx-876
  for k,o in enumerate([.19,.79]):
   yy=h[0,j]+o*(l-h)[0,j]+.53*np.sin(xx)
   u=X-xx-.8*k;v=Y-yy-.30*u
   face+=detail*(17*np.exp(-((u+.32)/1.8)**2-(v/.72)**2)-17*np.exp(-((u-.33)/1.10)**2-((v-1.08)/.91)**2))
 rgb=face[...,None]+np.array([6.7,2.1,-7.3])
 fill=fade*s((Y-h+1.1)/2.4)*s((l-Y+1.25)/2.7)
 contact=fade*np.exp(-((Y-l-2.0)/3.15)**2)*s((Y-l+.4)/2.72)
 out-=((13+8*g(1208,229,19,13))*contact)[...,None]
 rgb=(rgb*.69+patch*.31)
 out=out*(1-fill[...,None])+rgb*fill[...,None]
 mask=(fade>0)&(Y>=oldh-(7 if detail>1.17 else 3))&(Y<=np.maximum(oldl,l)+7)&(Y<242)
 z=np.where(mask[...,None],np.uint8(np.clip(out+.5,0,255)),np.uint8(a))
 assert np.array_equal(z[~mask],a[~mask])
 assert np.array_equal(z[X>=1240],a[X>=1240])
 return z
args=[(.6,.81,.65),(.88,.9,.80),(1.05,1.,1.0),(1.30,1.08,1.11),(.96,1.03,1.14),(1.,1.02,1.19)]
vals=[paint(*p) for p in args]; z=vals[-1]; rz=Image.fromarray(z); rr=Image.fromarray(np.uint8(ref))
diff=np.max(abs(z.astype(float)-a),axis=-1);red=z.copy(); m=diff>=6;red[m]=(red[m]*.30+np.array([251,32,28])*.70).astype('uint8')
def panel(items,labels,box,scale,ncols):
 w=(box[2]-box[0])*scale;h=(box[3]-box[1])*scale
 o=Image.new('RGB',(ncols*w,((len(items)+ncols-1)//ncols)*(h+21)),'#f8f2eb')
 for i,(pic,title) in enumerate(zip(items,labels)):
  xx=(i%ncols)*w;yy=(i//ncols)*(h+21)
  ImageDraw.Draw(o).text((xx+7,yy+5),title,fill='#38291f')
  o.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(xx,yy+21))
 return o
p='PIE_C_PERFIL_CONTINUO';crop=(262,0,382,76);full=(0,0,434,259)
rz.save(out/f'{p}_ESTUDIO.png')
panel([rr,img,rz,Image.fromarray(red)],['Original','947','953','Rojo / diff vs 947'],crop,4,2).save(out/f'{p}_MICRORRECORTES.png')
panel([rr,img,rz,Image.blend(rr,rz,.5)],['Original','947','953','Original / 953 (50%)'],full,1,2).save(out/f'{p}_COTEJO.jpg',quality=95)
for b,scale,sfx in [(crop,3,'SERIE'),(full,1,'SERIE_PIE')]:
 panel([rr,img]+[Image.fromarray(t) for t in vals],['Original','947','948','949','950','951','952','953'],b,scale,3).save(out/f'{p}_{sfx}.jpg',quality=93)
norm=[(1152,196,.48),(1166,204,.42),(1180,210,.43),(1194,216,.45),(1208,220,.42),(1222,226,.31),(1228,226,.23)]
t=np.arange(-21,23); strip=Image.new('RGB',(792,7*67),'#f8f2eb')
for i,(xx,yy,sl) in enumerate(norm):
 dx=-sl/np.hypot(sl,1);dy=1/np.hypot(sl,1)
 for j,u in enumerate((ref,a,z)):
  vv=np.stack([map_coordinates(u[...,k].astype(float),[yy+t*dy-175,xx+t*dx-876],order=1) for k in range(3)],-1)
  strip.paste(Image.fromarray(np.uint8(vv)[None]).resize((264,32),Image.Resampling.NEAREST),(264*j,i*67+16))
  d=ImageDraw.Draw(strip);d.text((264*j+4,i*67+2),f'{["Original","947","953"][j]} x{xx}',fill='black')
  for t0 in range(-20,22,5):
   col=264*j+6*(t0+21);d.text((col-3,i*67+51),str(t0),fill='black')
strip.save(out/f'{p}_NORMALES.png')
for xx,yy,_ in norm:
 mask=(abs(X-xx)<2.5)&(abs(Y-yy)<1.9)
 print(xx,[round(float(np.median(v[mask]@W)),1) for v in (a,ref,z)])
print('diff',int((diff>0).sum()),int(m.sum()))
