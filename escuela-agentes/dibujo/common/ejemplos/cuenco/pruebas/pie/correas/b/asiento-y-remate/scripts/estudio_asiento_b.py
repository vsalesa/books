"""Repaint B's turn and short receiving shadow. Reference pixels are only displayed."""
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
 z=np.clip(z,0,1); return z*z*(3-2*z)
def c(points):
 xx,yy=np.asarray(points).T
 return PchipInterpolator(xx,yy)(np.clip(X,xx[0],xx[-1]))
def g(xx,yy,sx,sy):
 return np.exp(-.5*((X-xx)/sx)**2-.5*((Y-yy)/sy)**2)
rng=np.random.default_rng(925); rnd=rng.normal(size=X.shape)
grain=2.2*rnd+15*gaussian_filter(rnd,(.65,1.3))+19*gaussian_filter(rnd,(1.6,2.2))
line=c([(1154,324),(1165,331),(1175,339),(1186,348),(1194,349),(1200,346),(1208,341),(1216,338),(1222,334)])
seat=c([(1137,370),(1150,362),(1160,357),(1172,352),(1183,350),(1195,349),(1211,343),(1225,338)])
geo=((X>=1137)&(X<=1224)&(Y>=316)&(Y<=374))
def paint(params):
 depth,roll,shift,wear,dye=params
 lower=line+shift*g(1193,348,18,14)+.54*np.sin(.44*X)+.4*np.sin(.89*X)
 advance=s((X-1154)/20)*s((1224-X)/10)
 # Mottled lower face, dropping away at the fold, not an extra band laid over it.
 inner=advance*s((Y-lower+21)/13)*s((lower-Y+.8)/2.75)*s((Y-317)/8)
 face=148-24*g(1175,339,10,9)-22*g(1207,341,12,8)
 face-=roll*np.exp(-((Y-lower+2.6)/3.2)**2)*(0.44+.56*s((X-1184)/19))
 face+=9*g(1186,341,6,3)-7*g(1201,339,6,4)
 if dye>1.3: face-=13*g(1187,341,7,5); face+=14*g(1208,345,7,3)
 face+=wear*(grain+4*np.sin(.30*X-.14*Y+.6*np.sin(.35*Y)))
 # The groundward stitches stop as the seam turns out of sight.
 for xx in (1166,1171,1178,1183,1190,1197,1205):
  j=xx-876; yy=lower[0,j]-3.4-(xx%3)*.51
  u=X-xx;v=Y-yy
  face+=wear*(13*np.exp(-((u+.3)/1.13)**2-((v-.45*u)/.68)**2)
             -18*np.exp(-((u-.35)/1.18)**2-((v-.45*u-1.08)/.91)**2))
 rgb=face[...,None]+np.array([6.7,2.1,-7.3])
 # The reference has a dark triangular contact on the receiver, not a light cutout.
 early=s((X-1138)/22); fade=s((1225-X)/19)
 core=np.exp(-((Y-seat)/4.3)**2)*early*fade
 wedge=g(1177,352,12.4,5.6)*s((X-1145)/20)
 shade=(depth*(.51*core+.70*wedge)+.24*depth*g(1202,352,11,4))*s((Y-327)/13)
 faded=s((Y-lower+1.3)/3.7)
 shade*=1-.76*inner
 z=a-shade[...,None]*np.array([.96,1.00,1.04])
 # Break the pale strip of the former seat and leave the brighter sole beyond it.
 strip=advance*faded*np.exp(-((Y-seat-6.1)/3.45)**2)
 z-=(dye*(12+10*g(1205,352,13,10))*strip)[...,None]
 z+=((grain*.43)*s(shade/22.0)*faded)[...,None]
 z=z*(1-inner[...,None])+rgb*inner[...,None]
 z=np.where(geo[...,None],np.uint8(np.clip(z+.5,0,255)),np.uint8(a))
 assert np.array_equal(z[~geo],a[~geo])
 return z
cfg=[(39,14,0,.8,.5),(53,18,1.6,1,.8),(57,21,0.2,1.3,1.1),(43,27,-1.7,.95,.9),(50,22,-.4,1.34,.83),(34,21,-.1,1.3,1.50)]
data=[paint(p) for p in cfg]
pick=5;z=data[pick];rz=Image.fromarray(z); rr=Image.fromarray(np.uint8(ref))
diff=np.max(abs(z.astype(float)-a),axis=-1);red=z.copy(); m=diff>=6;red[m]=(red[m]*.30+np.array([251,32,28])*.70).astype('uint8')
def panel(items,labels,box,scale,ncols=None):
 w=(box[2]-box[0])*scale;h=(box[3]-box[1])*scale
 n=ncols or len(items)
 o=Image.new('RGB',(n*w,((len(items)+n-1)//n)*(h+21)),'#f8f2eb')
 for i,(pic,title) in enumerate(zip(items,labels)):
  xx=(i%n)*w;yy=(i//n)*(h+21)
  ImageDraw.Draw(o).text((xx+7,yy+5),title,fill='#38291f')
  o.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(xx,yy+21))
 return o
p='PIE_B_ASIENTO_Y_REMATE';crop=(248,137,360,202);full=(0,0,434,259)
rz.save(out/f'{p}_ESTUDIO.png')
panel([rr,im,rz,Image.fromarray(red)],['Original','923','929','Rojo / diff vs 923'],crop,4,2).save(out/f'{p}_MICRORRECORTES.png')
panel([rr,im,rz,Image.blend(rr,rz,.5)],['Original','923','929','Original / 929 (50%)'],full,1,2).save(out/f'{p}_COTEJO.jpg',quality=95)
for b,scale,sfx in [(crop,3,'SERIE'),(full,1,'SERIE_PIE')]:
 panel([rr,im]+[Image.fromarray(q) for q in data],['Original','923','924','925','926','927','928','929'],b,scale,3).save(out/f'{p}_{sfx}.jpg',quality=93)
norm=[(1117,293,.27),(1134,300,.39),(1151,306,.48),(1168,317,.58),(1185,327,.63)]
t=np.arange(-27,38); strip=Image.new('RGB',(975,460),'#f8f2eb')
for i,(xx,yy,sl) in enumerate(norm):
 dx=-sl/np.hypot(sl,1);dy=1/np.hypot(sl,1)
 for j,u in enumerate((ref,a,z)):
  vals=np.stack([map_coordinates(u[...,k].astype(float),[yy+t*dy-175,xx+t*dx-876],order=1) for k in range(3)],-1)
  strip.paste(Image.fromarray(np.uint8(vals)[None]).resize((325,55),Image.Resampling.NEAREST),(325*j,i*92+19))
  d=ImageDraw.Draw(strip);d.text((325*j+4,i*92+3),f'{["Original","923","929"][j]} S{i+1}',fill='black')
  for t0 in range(-25,38,5):
   col=325*j+5*(t0+27);d.text((col-3,i*92+76),str(t0),fill='black')
strip.save(out/f'{p}_NORMALES.png')
for label,xx,yy in [('receptor',1179,352),('vuelta',1185,340),('remate',1208,345),('suela',1203,368),('piel',1155,340)]:
 mask=(abs(X-xx)<2.5)&(abs(Y-yy)<2.5)
 print(label,[round(float(np.median(v[mask]@W)),1) for v in (a,ref,z)])
print('diff',int((diff>0).sum()),int(m.sum()))
