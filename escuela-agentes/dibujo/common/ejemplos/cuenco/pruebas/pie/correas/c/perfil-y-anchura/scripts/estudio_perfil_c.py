"""Repaint C from measured profile observations; reference pixels appear only in diagnostics."""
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
def S(q): q=np.clip(q,0,1); return q*q*(3-2*q)
def pchip(z):
 k,v=np.asarray(z).T; s=PchipInterpolator(k,v)
 return lambda x:s(np.clip(x,k[0],k[-1]))
# Manual envelope read from the registered color image. Left high edge is clipped;
# below x=1145 it is not used as a corresponding measurement.
xx=[1120,1130,1140,1150,1160,1170,1180,1190,1200,1210,1220,1230,1238]
hi0=pchip(list(zip(xx,[177,172,171,172,174,177,181,184,188,191,194,195,195])))
lo0=pchip(list(zip(xx,[194,194,198,200,204,208,211,214,217,220,223,225,222])))
hiR=pchip(list(zip(xx,[174,174,177,181,185,190,195,198,202,207,211,214,216])))
loR=pchip(list(zip(xx,[195,198,202,206,210,214,217,222,226,231,236,237,233])))
centR=lambda x:.5*(hiR(x)+loR(x))
r=np.random.default_rng(907); noise=r.normal(size=X.shape)
fine=gaussian_filter(noise,.40)*4.4
leather=gaussian_filter(noise,(1.05,2.4))*22+gaussian_filter(noise,1.05)*12+fine*.63
pore=(np.maximum(noise-1.10,0)-np.maximum(np.roll(noise,1,axis=0)-1.25,0))*5.2
fold=.85*np.sin(X*.19+Y*.29)+.5*np.sin(X*.39-Y*.53)
def bounds(v):
 gain, trim, taper = [(1.,0.,0.),(.85,1.3,1.),(.94,0.,.85),(1.,-.7,.68),(1.,-.25,1.10)][v]
 w=lambda x:S((x-1125)/21)*S((1240-x)/15)
 off=lambda x:gain*w(x)
 hi=lambda x:hi0(x)+off(x)*(hiR(x)-hi0(x)+trim)-w(x)*.63*np.sin((x-1120)*.26)
 lo=lambda x:lo0(x)+off(x)*(loR(x)-lo0(x)-taper)+w(x)*.62*np.sin(x*.31)
 return hi,lo
def paint(v):
 hi,lo=bounds(v); h=hi(X); l=lo(X); oldHi,oldLo=hi0(X),lo0(X)
 editable=S((X-1125)/9)*S((1238-X)/9)
 # Old face now outside the new profile is restored with a skin underpainting.
 # Project from the existing ankle *on the left side of the knot*, never reference.
 phase=(Y-oldHi)/np.maximum(oldLo-oldHi,1)
 patch=map_coordinates(a@np.array([.213,.715,.072]),[y, np.clip(x+42,0,378)],order=1)
 skinv=194+4*np.sin((X-1191)*.025)+2.3*np.sin(Y*.22)+(patch-189)*.047+fine*.46
 skin=skinv[...,None]+np.array([4.3,1.2,-4.8])
 oldInk=S((Y-oldHi+1.5)/2.2)*S((h-Y+.6)/2.0)*editable
 if v==4:
  lum=a@np.array([.213,.715,.072])
  above=np.minimum(oldHi-5,h-2)-175
  anchor=map_coordinates(lum,[np.clip(above,0,258),x],order=1)
  fallback=map_coordinates(lum,[np.clip(y-7,0,258),np.clip(x+42,0,389)],order=1)
  mix=S((oldHi-179)/6)
  skinv=np.clip(anchor,173,218)*mix+np.clip(fallback,185,216)*(1-mix)
  donor=map_coordinates(lum-gaussian_filter(lum,1.3),[np.clip(y+15,0,258),np.clip(x+50,0,373)],order=1)
  skinv=skinv-(Y-oldHi)*.18+np.clip(donor,-8,8)*.46+fine*.38
  skin=skinv[...,None]+np.array([4.3,1.1,-4.8])
  oldInk=S((Y-oldHi+6)/4.5)*S((h-Y+1.3)/2.3)*editable
 # At the outer edge, no retouch outside the shape of the older study.
 footprint=((oldHi<=Y+(6 if v==4 else 1.5))&(X>=1126)&(Y<257))
 out=a*(1-(oldInk*footprint)[...,None])+skin*(oldInk*footprint)[...,None]
 p=(Y-h)/np.maximum(l-h,1)
 fill=S((Y-h+1)/1.9)*S((l-Y+1)/1.8)*editable
 light=np.exp(-((p-(.34+.08*np.sin(X*.072)))/(.22+.03*np.cos(X*.11)))**2)
 edge=np.exp(-((p-.90)/.108)**2)
 face=130 + 25*light-32*edge+6*np.sin((X-1110)*.056)+7*fold+leather+pore
 if v==0:face=face+5*light
 if v==2:face=face-4+7*(p>.55)
 if v==4:face=face-5+11*np.cos(X*.091+Y*.1)*light-10*S((X-1184)/40)+6*np.exp(-((p-.75)/.105)**2)-3*fold
 if v==3:face=face-3+5*fold+7*np.exp(-((p-.73)/.12)**2)
 # Short wear highlights and interrupted stitches follow the two edges; no line.
 for k,o in enumerate([.17,.77]):
  cx=1138.+2*k
  while cx<1230:
   cy=hi(cx)+o*(lo(cx)-hi(cx))+np.sin(cx*.63+k)*1.15
   s0=.54+.30*(1+np.cos(cx*.51))
   dx=X-cx;dy=Y-cy
   u=dx*.77+dy*.64; z=dy*.77-dx*.64
   heat=np.exp(-((u/s0)**2+((z+.36)/.56)**2)/2)
   hollow=np.exp(-((u/(s0*.79))**2+((z-1.1)/.66)**2)/2)
   face+=heat*(18.+10*np.sin(cx*.42)**2)-hollow*17.
   cx+=3.8+2.7*(1+np.sin(cx*.27+k))/2
 rgb=face[...,None]+np.array([6.7,2.3,-7.2])
 shadow=np.exp(-((Y-l-2.0)/3.3)**2)*S((Y-l+.9)/2.3)*editable*(.78+.22*np.sin(X*.38)**2)
 out=out-np.asarray(19+(18*S((X-1194)/34) if v==4 else 0))[...,None]*shadow[...,None]*(1-fill[...,None])
 out=out*(1-fill[...,None])+rgb*fill[...,None]
 keep=(X>=1127)&(X<1235)&(Y<243)
 result=np.uint8(np.clip(out+.5,0,255)); result=np.where(keep[...,None],result,a.astype('uint8'))
 assert np.array_equal(result[~keep],a[~keep])
 return result
def intercepts(xmid,top,bot):
 t=(centR(xmid+.25)-centR(xmid-.25))/.5
 nx=-t/np.hypot(t,1); ny=1/np.hypot(t,1); ymid=centR(xmid)
 ds=[brentq(lambda d:ymid+ny*d-f(xmid+nx*d),-42,42) for f in (top,bot)]
 return ds,tuple((xmid+nx*d,ymid+ny*d) for d in ds)
versions=[paint(v) for v in range(5)]
result=versions[-1]; h,l=bounds(4)
cols=[1152,1166,1180,1194,1208,1222,1228]
targets=[(hiR,loR),(hi0,lo0),(h,l)]; rows=[]
for u in cols:
 ans=[intercepts(u,*t) for t in targets]
 row=[u,*[[round(sum(a[0])/2,1),round(a[0][1]-a[0][0],1)] for a in ans]]
 rows.append(row); print(row)
ims=[Image.fromarray(np.uint8(ref)),img,Image.fromarray(result)]
red=result.copy(); diff=np.max(np.abs(result.astype(float)-a),axis=-1); m=diff>=6; red[m]=(red[m]*.30+np.array([250,35,32])*.70).astype('uint8')
def panel(items,labels,box,scale):
 sw=(box[2]-box[0])*scale;sh=(box[3]-box[1])*scale
 o=Image.new('RGB',(sw*len(items),sh+24),'#f4eee8');d=ImageDraw.Draw(o)
 for i,(pic,title) in enumerate(zip(items,labels)):
  d.text((i*sw+7,6),title,fill='#38291f')
  o.paste(pic.crop(box).resize((sw,sh),Image.Resampling.LANCZOS),(i*sw,24))
 return o
def annotate(i):
 # Plotted guide only, never included in the paint.
 pic=ims[i].resize((1302,777))
 dr=ImageDraw.Draw(pic)
 for u in cols:
  d,p=intercepts(u,*targets[i]); (xa,ya),(xb,yb)=[((xp-876)*3,(yp-175)*3) for xp,yp in p]
  dr.line((xa,ya,xb,yb),fill='#ffb437',width=2)
  for xo,yo in [(xa,ya),(xb,yb)]:dr.ellipse((xo-3,yo-3,xo+3,yo+3),outline='#a61a18',width=2)
  dr.text((xb+1,yb+9),str(u),fill='#771a1a')
 return pic
full=(0,0,434,259); crop=(241,0,386,83); p='PIE_PERFIL_CORREA_C'
panel([*ims,Image.blend(ims[0],ims[2],.5)],['Original','906','911','Original sobre 911 (50%)'],full,1).save(out/f'{p}_COTEJO.jpg',quality=94)
panel([*ims,Image.fromarray(red)],['Original','906','911','Rojo / diff vs 906'],crop,3).save(out/f'{p}_MICRORRECORTES.png')
panel([*ims[:2],*[Image.fromarray(v) for v in versions]],['Original','906','907','908','909','910','911'],crop,2).save(out/f'{p}_SERIE.jpg',quality=93)
b=tuple(k*3 for k in crop); views=[annotate(i).crop(b) for i in range(3)]
panel(views,['Original','906','911'],(0,0,views[0].width,views[0].height),1).save(out/f'{p}_SECCIONES.png')
ims[-1].save(out/f'{p}_ESTUDIO.png')
w=np.array([.213,.715,.072])
for q in [(1172,195),(1208,214),(1223,222)]:
 z=(abs(X-q[0])<3)&(abs(Y-q[1])<2)
 print(q,[round(float(np.median(v[z]@w)),1) for v in [a,ref,result]])
print('Changed (total, >=6)',np.sum(diff>0),m.sum())
for u in [1166,1194,1222]:
 samples=[]
 for arr,(top,bot) in zip([ref,a,result],targets):
  ds,points=intercepts(u,top,bot)
  px,py=np.mean(points,axis=0)
  win=(abs(X-px)<2.5)&(abs(Y-py)<2.5)
  samples.append(round(float(np.median(arr[win]@w)),1))
 print('Y prime / homologous midface ref/906/911',u,samples)
