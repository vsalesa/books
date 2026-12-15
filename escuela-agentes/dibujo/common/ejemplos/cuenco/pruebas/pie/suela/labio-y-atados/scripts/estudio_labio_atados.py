"""Reconstruct the raised footbed turn, fibre ties and seat below strap A."""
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
top=c([(968,397),(985,393),(1005,392),(1025,389),(1045,385),(1065,382),(1080,379),
       (1095,374),(1107,370),(1125,364),(1145,358),(1162,357)])
lip=c([(968,408),(985,409),(1005,407),(1025,403),(1045,399),(1065,394),(1080,389),
       (1095,385),(1107,380),(1125,373),(1145,369),(1162,366)])
support=c([(968,393),(985,390),(1005,388),(1025,384),(1045,380),(1065,378),(1080,376),
           (1095,373),(1107,369),(1125,365),(1145,360),(1162,356)])
rng=np.random.default_rng(939); n=rng.normal(size=X.shape)
grain=1.5*n+12*gaussian_filter(n,.65)+31*gaussian_filter(n,(1.6,3.8))
mode=[(21,.72,.57,-.8, .72),(34,.86,.92,0,.78),(42,1.08,1.06,1.1,.94),
      (33,.88,1.19,.25,1.17),(37,.96,1.17,.23,1.07),(34,1.07,1.4,.15,1.23)]
ties=[(979,1.16),(992,.75),(1005,1.23),(1012,.49),(1025,1.08),(1035,.89),(1048,1.18),(1059,.63),
      (1068,1.07),(1081,1.23),(1091,.70),(1104,1.35),(1114,.79),(1128,1.19),(1140,.78),(1151,.55)]
def draw(p):
 lift,shade,strength,mov,pore=p
 irregular=.34*np.sin(X*.46)+.34*np.cos(.21*X)+.63*np.sin(.10*X)
 edge=lip+mov+irregular
 v=Y-edge
 k=s((X-967)/18)*s((1162-X)/14)
 # Rebuild the upper face with changing value, a partly lost rolled edge and a short shadow.
 shelf=s((Y-top+.25)/2.75)*s((2.3-v)/5.7)*k
 raiseA=lift*(.45+.55*g(1063,392,49,11))*np.exp(-.5*((v+4.4+.98*np.sin(X*.12))/3.6)**2)
 raiseA*=.50+.33*np.sin(X*.102+1)**2+.08*np.cos(X*.45)
 topRelief=(14*g(1038,398,11,5)+13*g(1063,393,12,4))*s((Y-top)/2.5)*s((2-v)/6)
 mouthShade=shade*(18*g(1075,382,24,3.6)+16*g(1096,377,12,3.2))*s((Y-support+.3)/3.2)
 roll=shade*(12+7*g(1066,393,26,8))*np.exp(-.5*((v-3.1)/1.5)**2)
 taper=s((9.6-v)/3.0)*s((Y-top+.4)/3.3)*k
 delta=raiseA*shelf+topRelief*k+grain*.46*shelf-mouthShade*taper-roll*taper
 if strength>1.3:
  delta+=(18*g(1063,398,19,3.8)-16*g(1084,385,10,3.1)
          +12*g(996,402,13,3.3)-7*g(1020,402,6,3))*taper
  delta+=8*g(1055,399,20,3.2)*s((v+.7)/3)*taper
 # Visible ties start on top, bend across the edge, and terminate in the first course.
 for xx, amp in ties:
  dx=X-xx
  vv=v-(.48*np.sin(xx*.17)+.29)*dx
  arc=dx-(amp*.28*(vv+4)-.081*(vv+1.5)**2+.50)
  span=s((vv+4.9)/2)*s((4.8*amp-vv)/1.6)
  strand=np.exp(-(arc/(.62+amp*.22))**2)*span
  occlusion=np.exp(-((arc-1.10)/(.79+.16*amp))**2)*s((vv+4.5)/2)*s((5.6*amp-vv)/2.7)
  hole=np.exp(-((dx+.65)/1.36)**2-((vv+3.4)/.79)**2)
  delta+=taper*amp*strength*((25+5*np.sin(xx))*strand-15*occlusion-11*pore*hole)
 color=np.array([1.04,1.0,.90]); rgb=(grain*.14*shelf)[...,None]*np.array([.9,.15,-.65])
 z=a+delta[...,None]*color+rgb
 mask=(k>0)&(Y>top-.4)&(v<9.6)
 z=np.where(mask[...,None],np.uint8(np.clip(z+.5,0,255)),np.uint8(a))
 assert np.array_equal(z[~mask],a[~mask])
 assert np.array_equal(z[Y<=top-.4],a[Y<=top-.4])
 return z
versions=[draw(p) for p in mode]; z=versions[-1]; rz=Image.fromarray(z); rr=Image.fromarray(np.uint8(ref))
diff=np.max(abs(z.astype(float)-a),axis=-1);red=z.copy(); m=diff>=6;red[m]=(red[m]*.30+np.array([251,32,28])*.70).astype('uint8')
def panel(items,labels,box,scale,ncols):
 w=(box[2]-box[0])*scale;h=(box[3]-box[1])*scale
 o=Image.new('RGB',(ncols*w,((len(items)+ncols-1)//ncols)*(h+21)),'#f8f2eb')
 for i,(pic,title) in enumerate(zip(items,labels)):
  xx=(i%ncols)*w;yy=(i//ncols)*(h+21)
  ImageDraw.Draw(o).text((xx+7,yy+5),title,fill='#38291f')
  o.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(xx,yy+21))
 return o
p='PIE_LABIO_Y_ATADOS';crop=(88,180,281,253);full=(0,0,434,259)
rz.save(out/f'{p}_ESTUDIO.png')
panel([rr,im,rz,Image.fromarray(red)],['Original','935','941','Rojo / diff vs 935'],crop,3,2).save(out/f'{p}_MICRORRECORTES.png')
panel([rr,im,rz,Image.blend(rr,rz,.5)],['Original','935','941','Original / 941 (50%)'],full,1,2).save(out/f'{p}_COTEJO.jpg',quality=95)
for b,scale,sfx in [(crop,2,'SERIE'),(full,1,'SERIE_PIE')]:
 panel([rr,im]+[Image.fromarray(q) for q in versions],['Original','935','936','937','938','939','940','941'],b,scale,3).save(out/f'{p}_{sfx}.jpg',quality=93)
for label,xx,yy in [('labio delante',985,403),('labio centro',1064,399),('cara superior A estudio',1066,388),('giro bajo A estudio',1080,391),('conservacion B',1179,352)]:
 mask=(abs(X-xx)<2.5)&(abs(Y-yy)<2.5)
 print(label,[round(float(np.median(v[mask]@W)),1) for v in (a,ref,z)])
print('diff',int((diff>0).sum()),int(m.sum()))
