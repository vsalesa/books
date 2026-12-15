"""Repaint only B and its receiving footbed; use fixed witness normals on clean exports."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.interpolate import PchipInterpolator
base,source,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
img=Image.open(base).convert('RGB'); a=np.asarray(img,float);raw=np.asarray(Image.open(source).convert('RGB'))
y,x=np.indices((259,434),dtype=float);X=x+876;Y=y+175; W=np.array([.213,.715,.072])
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],-1)
def S(z): z=np.clip(z,0,1); return z*z*(3-2*z)
def smooth(p,xx=X):
 xs,ys=np.array(p).T;return PchipInterpolator(xs,ys)(np.clip(xx,xs[0],xs[-1]))
# Annotations from the wide and native views. The face ends where it turns in,
# and the surface which is hidden under A is not painted.
rails0hi=[(1079,279),(1095,281),(1115,285),(1135,287),(1150,290),(1170,299),(1190,315),(1206,332),(1209,336)]
rails0lo=[(1079,299),(1095,306),(1115,309),(1135,314),(1150,318),(1170,332),(1190,342),(1206,345),(1209,341)]
railshi=[(1079,273),(1095,271),(1115,274),(1135,279),(1150,285),(1170,295),(1190,303),(1210,318),(1218,340),(1216,345)]
railslo=[(1079,291),(1095,304),(1115,313),(1135,320),(1150,329),(1170,343),(1182,351),(1195,351),(1210,347),(1218,344)]
# Last top rail is ordered independently of the visible turn.
railshi=railshi[:-1]
rightA=smooth([(265,1066),(281,1074),(296,1084),(308,1090),(325,1099),(348,1111),(365,1113)],Y)
rng=np.random.default_rng(921); rawnoise=rng.normal(size=X.shape)
grain=rawnoise*1.35+gaussian_filter(rawnoise,.65)*4
leather=gaussian_filter(rawnoise,(.9,1.9))*22+gaussian_filter(rawnoise,(1.9,3.8))*30+grain
def bump(x,y,sx,sy):
 return np.exp(-.5*((X-x)/sx)**2-.5*((Y-y)/sy)**2)
def paint(v):
 # Curves tested together with face values, returned edge, partial stitch and seat.
 gain,turn,shadow,detail=[(.75,.70,.70,.8),(.95,.86,.75,.9),(1.,1.,.92,1.),(1.,.99,1.,1.15),(1.,1.,1.,1.13),(1.,1.,1.,.83)][v]
 oh,ol=smooth(rails0hi),smooth(rails0lo)
 h=(1-gain)*oh+gain*smooth(railshi)
 l=(1-gain)*ol+gain*smooth(railslo)
 h=h+(.56*np.sin(X*.31+1.4)+.48*np.cos(X*.13))*.8
 l=l+.85*np.sin(X*.24)+.42*np.sin(X*.49)
 if v==5:
  h=h+2.6*bump(1083,275,8,15)-1.4*bump(1130,284,12,16)
  l=l-2.2*bump(1208,346,10,10)
 keepA=S((X-rightA-.9)/2.0)
 geo=(X>=1077)&(X<1219)&(Y>265)&(Y<357)&(X>rightA+.6)
 vface=(Y-h)/(np.maximum(l-h,1))
 edge=S((Y-h+1.1)/2.2)*S((l-Y+1.1)/2.4)*keepA
 edge*=S((X-1076)/8.5)*S((1220-X)/6.0)
 edge*=1-.72*S((X-1212)/7)*S((Y-345)/5)
 # Short occlusion wedge under A, broad asymmetric upper face, then a darker bend.
 uturn=S((X-1156)/57)
 face=141+19*np.exp(-((vface-(.24+.12*np.sin(X*.052)))/.30)**2)
 face+=7*bump(1122,288,17,14)-12*bump(1141,305,15,12)+9*bump(1167,313,15,5)
 face-=26*np.exp(-((vface-.87)/.15)**2)*(.55+.45*uturn)
 face-=21*turn*uturn*S((vface-.25)/.66)
 face-=19*bump(1101,303,14,9)*np.exp(-np.maximum(0,(X-rightA-3))/17)
 face+=leather*detail+3.4*np.sin(.18*X+.27*Y+.72*np.sin(.24*X-.27*Y))
 if v>=3:
  face-=6*bump(1197,342,17,10)+6*bump(1122,296,22,10)
 # Small worn raised islands and sparse punctures with a shadow side.
 if v==5:
  # Narrow wear interruptions on upper shoulder; no perfectly straight rim.
  for tx,off in [(1114,3.8),(1128,4.0),(1147,4.3),(1155,3.6),(1179,4.4),(1192,4.1),(1201,4.3)]:
   ty=np.interp(tx,X[0],h[0])+off
   dx=X-tx;dy=Y-ty
   face-=24*np.exp(-(dx/1.26)**2-((dy-.36*dx)/.76)**2)
   face+=13*np.exp(-((dx-.27)/1.44)**2-((dy-.36*dx-1.11)/.66)**2)
  face+=10*bump(1122,281,18,8)-13*bump(1188,345,14,9)
 for xc in [1102,1107,1116,1121,1130,1139,1144,1152,1162,1169,1174,1183,1192,1200,1207]:
  yc=np.interp(xc,X[0],l[0])-2.5-(.9+.9*np.sin(xc*.74))
  dx=X-xc;dy=Y-yc
  k1=np.exp(-(dx/1.26)**2-((dy-dx*.39)/.78)**2)
  k2=np.exp(-((dx-.45)/.95)**2-((dy-dx*.39-1.1)/.80)**2)
  face+=((19+6*np.cos(xc*.3))*k1-20*k2)*detail
 # Paint on the target receiver, no broad flat band. Seat casts under leather only.
 under=np.exp(-((Y-l-2.0)/(2.9+1.0*uturn))**2)*S((Y-l+.2)/2.1)*keepA*S((X-1094)/14)*S((1218-X)/15)
 seat=np.exp(-((X-1184)/13.5)**2-((Y-351)/5.5)**2)*S((Y-l-.1)/3)*keepA
 z=a-(shadow*(under*(18+13*uturn)+(39 if v==5 else 27)*seat))[...,None]
 if v==5:
  root=S((X-rightA-.7)/1.1)*np.exp(-((X-rightA-3.1)/3.45)**2)
  z=z-(26*root*S((Y-271)/7)*S((302-Y)/8))[...,None]
  # lighter turn belongs to leather, not to the projecting separator on the skin
  face+=6*bump(1185,341,13,5)*S((vface-.44)/.40)
 rgb=face[...,None]+np.array([6.7,2.1,-7.3])
 z=z*(1-edge[...,None])+rgb*edge[...,None]
 # Don't leave a pale upper rim on medium tones. Preserve the A boundary itself.
 if v==4:
  facegloss=6*bump(1165,313,13,9)*S((.63-vface)/.30)
  z+=facegloss[...,None]*edge[...,None]
 z=np.uint8(np.clip(z+.5,0,255));z=np.where(geo[...,None],z,a.astype('uint8'))
 assert np.array_equal(z[~geo],a[~geo])
 return z
versions=[paint(v) for v in range(6)]
result=versions[-1]; re=Image.fromarray(np.uint8(ref)); painter=Image.fromarray(result)
red=result.copy(); diff=np.max(np.abs(result.astype(float)-a),axis=-1);m=diff>=6;red[m]=(red[m]*.30+np.array([250,35,32])*.70).astype('uint8')
def panel(items,labels,box,scale):
 sw=(box[2]-box[0])*scale;sh=(box[3]-box[1])*scale
 o=Image.new('RGB',(sw*len(items),sh+24),'#f4eee8');d=ImageDraw.Draw(o)
 for i,(pic,title) in enumerate(zip(items,labels)):
  d.text((i*sw+7,6),title,fill='#38291f')
  o.paste(pic.crop(box).resize((sw,sh),Image.Resampling.LANCZOS),(i*sw,24))
 return o
full=(0,0,434,259); crop=(192,89,345,189);p='PIE_B_PERFIL_Y_APOYO'
panel([re,img,painter,Image.blend(re,painter,.5)],['Original','917','923','Original sobre 923 (50%)'],full,1).save(out/f'{p}_COTEJO.jpg',quality=94)
panel([re,img,painter,Image.fromarray(red)],['Original','917','923','Rojo / diff vs 917'],crop,3).save(out/f'{p}_MICRORRECORTES.png')
panel([re,img,*[Image.fromarray(v) for v in versions]],['Original','917','918','919','920','921','922','923'],crop,2).save(out/f'{p}_SERIE.jpg',quality=93)
painter.save(out/f'{p}_ESTUDIO.png')
witness=[(1117,293,.27),(1134,300,.39),(1151,306,.48),(1168,317,.58),(1185,327,.63)]
# Fixed reference normals used for independent reads; export the same sample strips
# before adding any manually read edge marks. Values follow st=−27…+37 px.
tt=np.arange(-27,38); zimgs=[re,img,painter]; strips=Image.new('RGB',(3*65*5,5*94),'#f8f3ec')
for j,(xx,yy,slope) in enumerate(witness):
 dx=-slope/np.hypot(slope,1);dy=1/np.hypot(slope,1)
 for i,array in enumerate([ref,a,result]):
  cols=np.array([map_coordinates(array[...,k].astype(float),[yy+tt*dy-175,xx+tt*dx-876],order=1) for k in range(3)]).T
  st=Image.fromarray(np.uint8(cols)[None,:,:]).resize((65*5,46),Image.Resampling.NEAREST)
  strips.paste(st,(i*65*5,j*94+20))
  d=ImageDraw.Draw(strips); d.text((i*65*5+4,j*94+3),f'{["Original","917","923"][i]}   S{j+1}',fill='black')
  for t in range(-25,38,5):
   xxp=i*65*5+(t+27)*5+2; yy0=j*94+66
   d.line((xxp,yy0,xxp,yy0+5),fill='#67493c')
   d.text((xxp-4,yy0+6),str(t),fill='black')
strips.save(out/f'{p}_NORMALES.png')
for name,u,v in [('alta',1130,287),('cara',1151,310),('vuelta',1185,340),('receptor',1179,352),('piel',1155,340)]:
 z=(abs(X-u)<2.5)&(abs(Y-v)<2.5);print(name,[round(float(np.median(grid[z]@W)),1) for grid in (a,ref,result)])
print('Difference vs 917 (total, max RGB >=6):',np.sum(diff>0),m.sum())
# Optional reading aid: place the same witness lines over the unmarked exports.
crop_w=(198,86,345,190); z=4
o=Image.new('RGB',(147*z*3,104*z+24),'#f8f2eb')
for i,src in enumerate(zimgs):
 im=src.crop(crop_w).resize((147*z,104*z));d=ImageDraw.Draw(im)
 for j,(xx,yy,slope) in enumerate(witness):
  dx=-slope/np.hypot(slope,1);dy=1/np.hypot(slope,1)
  t=lambda s:((xx+s*dx-876-crop_w[0])*z,(yy+s*dy-175-crop_w[1])*z)
  d.line([t(-27),t(37)],fill='#9e342b',width=1)
  for s in [-25,-20,-15,0,15,20,25]:
   a0,b0=t(s);d.ellipse((a0-2,b0-2,a0+2,b0+2),fill='#e8a524')
  d.text(t(-30),str(j+1),fill='#72231f')
 ImageDraw.Draw(o).text((i*147*z+8,6),['Original','917','923'][i],fill='black')
 o.paste(im,(147*z*i,24))
o.save(out/f'{p}_ESTACIONES.jpg',quality=92)
