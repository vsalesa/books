"""Repaint three heel planes, preserving outlines and the sole/strap value order."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.ndimage import gaussian_filter
d=Path(__file__).parent
p=Path(sys.argv[1])
argv=sys.argv
try:
    sys.argv=[str(p),str(d),argv[2]]
    n={}; src=p.read_text()
    exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),n)
finally:
    sys.argv=argv
g=n['g'];base,ref=n['base'],n['ref'];rgb=np.asarray(base,dtype=float)
A,B,C,D=[g[k] for k in ('A','B','C','D')]
X,Y=g['X'],g['Y']; top=g['top']; v=g['v']
lm=np.array([.213,.715,.072]); val=rgb@lm
def poly(p,s):
    m=Image.new('L',base.size)
    ImageDraw.Draw(m).polygon([(x-876,y-175) for x,y in p],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(s)),float)/255
def spot(x,y,a,b):return np.exp(-.5*((X-x)/a)**2-.5*((Y-y)/b)**2)
def ramp(a,b,t):return np.clip((X-a)/t,0,1)*np.clip((b-X)/t,0,1)
heel=ramp(1173,1290,15)
# Select explicit faces. Any blend into adjacent unpainted skin, or across
# heel leather onto the platform, is clipped by the existing masks.
platform=g['shelf']*(np.maximum.reduce((A,B,C,D))==0)*heel
wall=g['wall']*(np.maximum.reduce((A,B,C,D))==0)*heel
leather=D*(np.maximum.reduce((A,B,C))==0)*ramp(1229,1291,9)
under=poly([(1217,336),(1225,331),(1249,325),(1266,316),(1277,306),(1279,310),(1269,322),(1249,332),(1231,338)],2.1)
pface=poly([(1185,349),(1197,342),(1227,338),(1255,329),(1276,315),(1282,318),(1271,328),(1235,344),(1194,352)],3.8)
# Rebuild broad values rather than accent the old line. The ledge is interrupted
# where D sits; the wall continues under it in carved, differently-facing planes.
t_platform=181+17*pface-18*under
tw=185-19*np.clip((v-.35)/.8,0,1)
wall_facets=[([(1187,348),(1205,342),(1214,341),(1204,354),(1188,358)],10),
 ([(1214,341),(1234,336),(1227,347),(1207,352)],-12),
 ([(1234,336),(1254,328),(1250,341),(1229,348)],14),
 ([(1255,329),(1268,323),(1275,321),(1263,337),(1249,342)],-11),
 ([(1272,323),(1289,313),(1285,324),(1265,337)],12)]
for pts,tone in wall_facets:tw+=tone*poly(pts,1.9)
# Shorter, stopped highlight and a return in its own dark across the heel arc.
dface=poly([(1263,320),(1270,303),(1275,283),(1273,269),(1279,264),(1283,283),(1283,305),(1272,317)],2.6)
droll=poly([(1241,327),(1249,320),(1263,309),(1270,297),(1276,302),(1268,316),(1250,328)],1.9)
td=157+18*dface-23*droll
# Carry some existing high-frequency signal, never copy the reference.
grain=val-gaussian_filter(val,1.35)
tgt=[t_platform+.27*grain,tw+.40*grain,td+.25*grain]
masks=[platform,wall,leather]
V={}
for number,amounts in {815:(.87,0,0),816:(0,.83,0),817:(0,0,.92),818:(.91,.88,.92),819:(.65,.94,.76)}.items():
    field=sum(np.clip(q,0,1)*a*(t-val) for q,a,t in zip(masks,amounts,tgt))
    ar=np.uint8(np.clip(np.rint(rgb+field[...,None]*np.array([1.019,1.,.959])),0,255))
    ch=np.any(ar!=rgb,axis=-1);assert not np.any(ch&~((platform>0)|(wall>0)|(leather>0))) and not np.any(ch&((A>0)|(B>0)|(C>0)))
    V[number]=(Image.fromarray(ar),ch)
    print(number,int(ch.sum()),[int((ch&(q>.15)).sum()) for q in masks], [round(float(np.median((ar@lm)[q>.50])),1) for q in masks])
best=int(argv[3]) if len(argv)>3 else 818
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
def crop(i,b):return i.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
def put(m,i,t,x,y,w,h):
    r=min(w/i.width,h/i.height)
    m.paste(i.resize((round(i.width*r),round(i.height*r)),Image.Resampling.BICUBIC),(x,y))
    ImageDraw.Draw(m).text((x+3,y-17),t,fill='#38291f',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14))
pre='PIE_TALON_PLANOS_INDEPENDIENTES_'
box=(1182,282,1289,359)
z=Image.new('RGB',(1260,1020),'#f4ede3')
for i,(t,k) in enumerate([('Original',ref),('690',base)]+[(str(j),x[0]) for j,x in V.items()]+[('50 %',Image.blend(ref,im,.5))]):
    x,y=i%3*420,i//3*340;put(z,k,t,x,y+22,416,179);put(z,crop(k,box),t,x,y+228,415,106)
z.save(pre+'COTEJO.jpg',quality=90,optimize=True)
z=Image.new('RGB',(896,340),'#f4ede3')
for row,b in enumerate([(1177,315,1288,360),(1231,272,1291,334)]):
    for col,(t,k) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        put(z,crop(k,b),t,col*224,row*170+25,218,139)
z.save(pre+'MICRORRECORTES.png',optimize=True)
