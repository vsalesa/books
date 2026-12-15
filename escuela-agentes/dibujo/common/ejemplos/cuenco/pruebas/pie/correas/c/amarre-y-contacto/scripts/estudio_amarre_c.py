"""Paint study on a copy: original is used only for the comparison and samples."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import CubicSpline
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt
base_path,source,out=map(Path,sys.argv[1:4]); out.mkdir(parents=True,exist_ok=True)
base=Image.open(base_path).convert('RGB'); a=np.asarray(base,dtype=float)
raw=np.asarray(Image.open(source).convert('RGB'))
y,x=np.indices((259,434),dtype=float); X=x+876; Y=y+175
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],axis=-1)
W=np.array([.213,.715,.072])
rng=np.random.default_rng(905); n=rng.normal(size=x.shape)
grain=gaussian_filter(n,.6)*4+gaussian_filter(n,(2.3,.65))*9
def S(z):
 z=np.clip(z,0,1); return z*z*(3-2*z)
def along(points,amount=220):
 p=np.asarray(points,float); knots=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,:2],axis=0),axis=1))]
 s=np.linspace(0,knots[-1],amount); vals=CubicSpline(knots,p,axis=0)(s)
 d=np.full(x.shape,np.inf); side=np.zeros(x.shape); t0=side.copy(); wd=side.copy()
 for i,(px,py,r) in enumerate(vals):
  q=(X-px)**2+(Y-py)**2; sel=q<d; d[sel]=q[sel]
  tang=vals[min(i+1,amount-1),:2]-vals[max(0,i-1),:2]
  side[sel]=((X[sel]-px)*tang[1]-(Y[sel]-py)*tang[0])/np.linalg.norm(tang)
  t0[sel]=s[i]; wd[sel]=r
 return np.sqrt(d),side,t0,wd
def bound(lo,hi):
 return S((X-lo[0])/2)*S((Y-lo[1])/2)*S((hi[0]-X)/2)*S((hi[1]-Y)/2)
# Erase the two ornamental U outlines by interpolating only the neighbouring
# study's ankle paint. Keep the existing exterior return and lower D intact.
old_a=along([(1240,210,3),(1235,230,4),(1230,255,5),(1230,274,6),(1232,282,5),(1237,281,5),(1240,271,5),(1239,254,5),(1241,243,4)])[0]
old_b=along([(1252,210,4),(1260,228,5),(1264,246,6),(1266,257,6),(1263,263,7),(1256,258,5),(1254,241,5),(1251,234,5)])[0]
old=S((7.5-np.minimum(old_a,old_b))/2)*bound((1221,224),(1274,290))
missing=old>.04
idx=distance_transform_edt(missing,return_distances=False,return_indices=True)
patch=a[tuple(idx)]
for _ in range(58):
 for c in range(3):
  b=gaussian_filter(patch[...,c],.95)
  patch[...,c]=np.where(missing,b,a[...,c])
skin=a*(1-old[...,None])+(patch+grain[...,None]*.37)*old[...,None]
# Main face, root shadow, curled front loop and subordinate loop are independent.
front=along([(1192,215,7),(1206,218,7),(1220,221,7),(1232,222,6),(1242,221,5)])
main=along([(1236,229,4.2),(1233,240,4.3),(1232,254,4),(1235,272,4.5),(1237,288,4),(1237,298,3.8),(1233,306,2.4),(1232,313,2.8),(1235,317,2)])
back=along([(1257,223,3.3),(1258,231,3.6),(1254,237,3.7),(1247,240,3.1),(1240,239,2.7)])
knot=along([(1229,214,3.0),(1236,214,4.0),(1242,220,5.4),(1244,227,5.6),(1242,234,4.1),(1238,240,3.2)])
rim=along([(1256,225,2.6),(1263,229,2.7),(1269,235,2.7),(1274,242,1.9)])
twin=along([(1240,231,2.4),(1238,244,2.5),(1239,254,2.5),(1242,274,2.7),(1244,286,2.3),(1243,294,2.4),(1239,302,2.2),(1234,306,1.9)])
root=along([(1205,228,5),(1219,232,6),(1231,235,6.1),(1242,241,5.6),(1252,243,3.6),(1260,245,2.6)])
def blend(img,delta,op):
 return img+np.asarray(delta)[...,None]*op[...,None]
def paint(img,q,level,opacity,shine,rough):
 d,h,t,w=q; pos=h/(w+.01)
 op=S((w+.75-d)/1.4)*opacity
 val=level+shine*np.exp(-((pos-.27)/.57)**2)-25*np.exp(-((pos+.8)/.44)**2)
 val=val+7*np.sin(t*.19+.35*np.sin(t*.16))+4*np.cos(.46*t+.9*h)+grain*rough
 # Slightly pale glints and warm middle tones instead of white outlining.
 rgb=val[...,None]+np.array([6.7,3.1,-8.6])
 return img*(1-op[...,None])+rgb*op[...,None]
def render(v):
 erase,vol,cast,wear,strength=[(.9,.89,.53,.44,.8),(.96,.95,.75,.70,.9),(1,1,.95,.86,1),(1,.99,1,.98,1),(1,1,1,1,1)][v]
 img=a*(1-erase)+skin*erase
 # Muted light with more worn, mottled middle tones; do not extend strap.
 img=blend(img,(-10 if v<4 else 20)+grain*1.65-4*np.sin(X*.29+Y*.1),S((front[3]+1-front[0])/3)*bound((1198,208),(1246,227))*wear)
 shadow=S((root[3]+3-root[0])/7)*bound((1198,225),(1265,253))
 ds,hs,ts,ws=main
 shadow2=np.exp(-((hs+3.1)/5.5)**2)*S((ws+10-ds)/8)*S((Y-226)/7)*S((322-Y)/9)
 img=blend(img,-31*cast,shadow)
 img=blend(img,-19*cast,shadow2)
 img=paint(img,rim,124,vol*.78,32,wear*.9)
 img=paint(img,back,109,vol,45,wear)
 if v==4:
  # Recover the two contiguous surfaces, ending together without a white hole.
  img=paint(img,twin,113,.94,31,1.48)
  img=paint(img,main,127,strength,39,wear*1.61)
  border=S((rim[3]+2-rim[0])/3)*bound((1255,226),(1277,246))
  img=blend(img,-12+grain*1.4,border*.8)
 else:
  img=paint(img,main,126-4*v,strength,43,wear*1.23)
 # Thin break in the worn face, not a copied double outline.
 wearline=S((.9-np.abs(main[1]-1.2))/1.0)*S((main[2]-16)/10)*S((91-main[2])/7)
 img=blend(img,13,wearline*wear*np.clip(.55+.55*np.sin(main[2]*.49),0,1))
 img=paint(img,knot,118,vol,55,wear)
 img=np.uint8(np.clip(img+.5,0,255))
 margin=bound((1189,206),(1280,326))>0
 img=np.where(margin[...,None],img,a.astype('uint8'))
 # Protect outside region, including sole and existing D contact below.
 assert np.array_equal(img[~margin],a[~margin])
 return img
versions=[render(v) for v in range(5)]
result=versions[-1]; imgs=[Image.fromarray(np.uint8(ref)),base,Image.fromarray(result)]
red=result.copy(); diff=np.max(np.abs(result.astype(float)-a),axis=-1)
m=diff>=6; red[m]=(red[m]*.30+np.array([249,30,31])*.70).astype('uint8')
imgs.append(Image.fromarray(red))
def panel(items,labels,box,scale):
 sw=(box[2]-box[0])*scale; sh=(box[3]-box[1])*scale
 im=Image.new('RGB',(sw*len(items),sh+24),'#f7f2eb'); dr=ImageDraw.Draw(im)
 for i,(pic,label) in enumerate(zip(items,labels)):
  dr.text((i*sw+7,6),label,fill='#38291f')
  im.paste(pic.crop(box).resize((sw,sh),Image.Resampling.LANCZOS),(i*sw,24))
 return im
p='PIE_AMARRE_C'; crop=(319,31,410,151)
panel(imgs,['Original','901','906','Rojo / diff vs 901'],crop,4).save(out/f'{p}_MICRORRECORTES.png')
over=Image.blend(imgs[0],imgs[2],.5)
top=panel([*imgs[:3],over],['Original','901','906','50% (diagnostic)'],(0,0,434,259),1)
top.save(out/f'{p}_COTEJO.jpg',quality=95,subsampling=0)
plan=panel([imgs[0],base,*[Image.fromarray(v) for v in versions]],['Original','901','902','903','904','905','906'],crop,2)
plan.save(out/f'{p}_SERIE.jpg',quality=93)
imgs[2].save(out/f'{p}_ESTUDIO.png')
for name,(cx,cy,w,h) in {'nudo':(1242,225,3,7),'cabo':(1236,286,4,10),'piel junto':(1248,270,7,9),'cara C':(1220,219,7,4)}.items():
 mask=(abs(X-cx)<w/2)&(abs(Y-cy)<h/2); print(name,[round(float(np.median(im[mask]@W)),1) for im in [a,ref,result]])
print('Changed >= 6:',m.sum(),'Different:',np.sum(diff>0))
