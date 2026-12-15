"""Repaint only the visible entry of C. Reference is for mapped diagnostics, never paint."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.optimize import brentq
base,source,out=map(Path,sys.argv[1:4]); out.mkdir(parents=True,exist_ok=True)
img=Image.open(base).convert('RGB'); a=np.asarray(img,float);raw=np.asarray(Image.open(source).convert('RGB'))
y,x=np.indices((259,434),dtype=float); X=x+876; Y=y+175
coords=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],coords,order=1) for k in range(3)],-1)
def S(z):z=np.clip(z,0,1);return z*z*(3-2*z)
def f(p):
 axis,val=np.array(p).T;fun=PchipInterpolator(axis,val)
 return lambda x:fun(np.clip(x,axis.min(),axis.max()))
w=np.array([.213,.715,.072]); lum=a@w
r=np.random.default_rng(912); grains=r.normal(size=X.shape)
grain=gaussian_filter(grains,(1.9,.8))*7+grains*1.6
minx,maxx=1194,1240
hi0=f([(1194,199.2),(1200,201.1),(1208,205.7),(1215,209.2),(1222,210.7),(1228,208.3),(1233,204.3),(1237,202.5)])
low0=f([(1194,220.3),(1208,226.6),(1215,229.9),(1222,235),(1228,236.7),(1233,234.7),(1237,231.7)])
refHi=f([(1216,209),(1222,212.1),(1228,214),(1233,215.9),(1237,217.2)])
refLo=f([(1216,234.1),(1222,235.8),(1228,236.5),(1233,233.0),(1237,230)])
# Exactly these positions can alter the upper rim while the knot's painted core stays frozen.
def bounds(v):
 amount=[.68,.92,1.,1.,1.,1.][v]
 hi=lambda x:hi0(x)+amount*S((x-1218)/8)*(refHi(x)-hi0(x))
 lo=lambda x:low0(x)+amount*S((x-1220)/6)*(refLo(x)-low0(x))
 return hi,lo
def cross(x0,top,bot):
 slope=(refHi(x0+.2)-refHi(x0-.2))/.4
 dx=-slope/np.hypot(slope,1);dy=1/np.hypot(slope,1)
 yc=(refHi(x0)+refLo(x0))/2
 ds=[brentq(lambda d:yc+d*dy-e(x0+dx*d),-35,40) for e in (top,bot)]
 return ds,tuple((x0+dx*d,yc+dy*d) for d in ds)
def render(v):
 top,bottom=bounds(v); h=top(X); l=bottom(X)
 oldHi=hi0(X); oldLo=low0(X); t=(Y-h)/(l-h)
 core=S((X-1218)/9)*S((1241-X)/7)
 core*=1.-S((X-1233)/4)*S((Y-209)/7)
 # Remove the old square step, using study skin above and left of the band.
 donor=map_coordinates(lum,[np.clip(19.2+(y-28)*.86,0,38),np.clip(x-26,0,432)],order=1)
 skinv=190+7*np.sin((X-1201)*.067)+.50*(donor-195)+grain
 # Narrow curved ankle plane shadow in front of the knot, not a sharp outline.
 skinv-=9*np.exp(-((X-1232+(Y-210)*.13)/5.5)**2)*S((Y-197)/16)
 skin=skinv[...,None]+np.array([4.3,1.3,-4.5])
 repair=S((Y-oldHi+6.6)/5.4)*S((h-Y+1.55)/2.9)*core
 if v>=3:
  # Carry the correction above the band far enough to erase the old upward hook.
  repair=np.maximum(repair,.87*np.exp(-((X-1232.5)/4.3)**2)*S((Y-192)/8)*S((217-Y)/5)*S((1240-X)/3))
 z=a*(1-repair[...,None])+skin*repair[...,None]
 # Transport *study leather* along the new band profile then rebuild its facets.
 # Homologous source is the corresponding cross section of the 911 leather.
 oldY=oldHi+np.clip(t,.07,.93)*(oldLo-oldHi)
 warp=np.stack([map_coordinates(a[...,k],[oldY-175,x],order=1) for k in range(3)],-1)
 face=warp@w
 smoothFace=gaussian_filter(face,1.8)
 pore=(face-smoothFace)*.83
 glint=np.exp(-((t-.35-.08*np.cos(X*.18))/.18)**2)*(.72+.28*np.sin((X-1218)*.77))
 roll=np.exp(-((t-.82)/.12)**2)
 cv=np.exp(-((X-1230-(t-.48)*6.5)/5.8)**2-((t-.52)/.36)**2)
 fac=face*.57+51-7*np.sin((X-1221)*.27)+11*glint-19*roll - ((24,32,38,34,41,39)[v])*cv+grain*.58+pore*.32
 # worn edge thread entries: only where the strand is supported by leather.
 for tx,orient in [(1220,.76),(1225,.74),(1229,.63)]:
  denom=np.clip(l-h,13,50)
  sdx=(X-tx)/1.45;sdy=(t-orient-.017*(X-tx))*denom
  fac += 22*np.exp(-(sdx*sdx+(sdy/.74)**2)*.7)-18*np.exp(-(sdx*sdx+((sdy-1.25)/.77)**2)*.85)
 fill=S((Y-h+1)/1.65)*S((l-Y+1)/1.7)*core
 leather=fac[...,None]+np.array([6.7,2.4,-7.2])
 z=z*(1-fill[...,None])+leather*fill[...,None]
 # A short shadow starts exactly at contact and expands to a softer patch on skin.
 hx=1224+(Y-237)*(-.27)
 inner=np.exp(-((X-hx)/5.3)**2)*S((Y-l+.1)/3.2)*S((248-Y)/6)
 outer=np.exp(-((X-hx+1.0)/8.1)**2)*S((Y-l)/6)*S((259-Y)/14)
 shade=(inner*(.84,.93,1.,.92,1.,1.)[v]*34 + outer*(.38,.55,.72,.72,1.,.90)[v]*26)
 z-=shade[...,None]*S((X-1212)/12)[...,None]*S((1238-X)/7)[...,None]
 if v>=4:
  # Restore lift in the overly-dark middle spot without moving the band.
  mid=16*np.exp(-((X-1194)/11.5)**2-((Y-(209+(X-1194)*.36))/5.0)**2)
  quiet=9*np.exp(-((X-1221)/11.9)**2-((Y-(223+(X-1221)*.33))/5.8)**2)
  z=z+(mid-quiet)[...,None]
 if v==5:
  # Extra wedge test: wider under the band, tapering towards the end of the contact,
  # with the edge of the knot still protected by the same holdout below.
  wedge=np.exp(-((X-(1221.7-(Y-241)*.43))/6.9)**2-((Y-240)/10.5)**2)*S((Y-l+.2)/3.2)
  z=z-(31+grain*.92)[...,None]*wedge[...,None]
  # Connect the patch at the upper step to the surrounding skin (avoid a lone dot).
  hook=np.exp(-((X-1230.9)/3.4)**2-((Y-196)/4.7)**2)*S((205-Y)/4)
  z=z*(1-hook[...,None]*.91)+skin*hook[...,None]*.91
 geo=(X>=1175)&(X<1240)&(Y>=191)&(Y<260)
 # Everything at and beyond the front strand's own turn and long tail stays exact.
 geo&=~((X>=1230)&(Y>231+np.maximum(0,(1234-X))*1.6))
 z=np.uint8(np.clip(z+.5,0,255));z=np.where(geo[...,None],z,a.astype('uint8'))
 assert np.array_equal(z[~geo],a[~geo])
 return z
versions=[render(v) for v in range(6)]
result=versions[-1]; h,l=bounds(5)
print('Approx. traced normal width in px, study/reference/candidate:')
for u in [1226,1228,1230]:
 print(u,[round(s[1]-s[0],1) for s in [cross(u,hi0,low0)[0],cross(u,refHi,refLo)[0],cross(u,h,l)[0]]])
for name,ax,ay in [('edge/skin',1231,206),('root/contact',1226,227),('shadow/skin',1221,241),('preserved tie',1240,231),('mid leather',1193,211)]:
 q=(abs(X-ax)<2.5)&(abs(Y-ay)<2.5)
 print('median Y prime / 911/ref/917',name,[round(float(np.median(v[q]@w)),1) for v in (a,ref,result)])
re=Image.fromarray(np.uint8(ref)); painter=Image.fromarray(result)
red=result.copy(); diff=np.max(np.abs(result.astype(float)-a),axis=-1); m=diff>=6; red[m]=(red[m]*.30+np.array([250,35,32])*.70).astype('uint8')
def panel(items,labels,box,scale):
 sw=(box[2]-box[0])*scale;sh=(box[3]-box[1])*scale
 o=Image.new('RGB',(sw*len(items),sh+24),'#f4eee8');d=ImageDraw.Draw(o)
 for i,(pic,title) in enumerate(zip(items,labels)):
  d.text((i*sw+7,6),title,fill='#38291f')
  o.paste(pic.crop(box).resize((sw,sh),Image.Resampling.LANCZOS),(i*sw,24))
 return o
full=(0,0,434,259); crop=(306,10,406,90); p='PIE_ENCAJE_CORREA_C'
panel([re,img,painter,Image.blend(re,painter,.5)],['Original','911','917','Original sobre 917 (50%)'],full,1).save(out/f'{p}_COTEJO.jpg',quality=94)
panel([re,img,painter,Image.fromarray(red)],['Original','911','917','Rojo / diff vs 911'],crop,4).save(out/f'{p}_MICRORRECORTES.png')
panel([re,img,*[Image.fromarray(v) for v in versions]],['Original','911','912','913','914','915','916','917'],crop,2).save(out/f'{p}_SERIE.jpg',quality=93)
painter.save(out/f'{p}_ESTUDIO.png')
print('Difference vs 911 (total, max RGB >=6):',np.sum(diff>0),m.sum())
