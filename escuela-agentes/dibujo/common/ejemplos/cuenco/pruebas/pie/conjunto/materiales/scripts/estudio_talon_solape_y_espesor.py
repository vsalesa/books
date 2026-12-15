"""Measure registered heel profiles and test the D/footbed overlap on a study copy."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter
d=Path(__file__).parent
p=Path(sys.argv[1]); argv=sys.argv
try:
    sys.argv=[str(p),str(d),argv[2]]
    n={};src=p.read_text();exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),n)
finally:sys.argv=argv
g=n['g'];base,ref=n['base'],n['ref'];rgb=np.asarray(base,dtype=float);lm=np.array([.213,.715,.072])
L=rgb@lm
A,B,C,D=[g[k] for k in ('A','B','C','D')]
X,Y=g['X'],g['Y'];O=(876,175)
# These traces are visually marked, not color masks. In the reference, the
# wall begins at the leather seat and stops before the cast ground shadow.
measure_x=[1195,1210,1225,1240,1255,1270]
ref_top=[341,336,332,328,322,315]
ref_low=[354,351,347,342,338,330]
base_top=[349,345,340,335,329,323]
base_low=[361,356,352,348,342,335]
guide_ref=[(1278,268),(1280,287),(1277,303),(1267,318),(1257,324)]
guide_base=[(1264,268),(1262,288),(1253,304),(1241,314),(1234,320)]
for j,x in enumerate(measure_x):
    print('section',x,ref_low[j]-ref_top[j],base_low[j]-base_top[j])
def poly(p,s):
    m=Image.new('L',base.size)
    ImageDraw.Draw(m).polygon([(x-O[0],y-O[1]) for x,y in p],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(s)),float)/255
# Use exact existing silhouette guards. Because the paths differ, this is a
# constrained change to visible overlap, not a reconstruction of hidden leather.
other=np.maximum.reduce((A,B,C))
safe_d=(other==0)*D
safe_s=(np.maximum.reduce((A,B,C,D))==0)*g['shelf']
def mix_masks(deep=False):
    d_edge=safe_d*poly([(1234,322),(1240,315),(1254,305),(1264,299),(1265,304),(1254,318),(1242,324)],1.35)
    d_wedge=safe_d*poly([(1250,324),(1260,317),(1272,304),(1277,307),(1273,317),(1265,323),(1254,328)],1.8)
    base_ledge=safe_s*poly([(1236,334),(1250,328),(1262,322),(1275,314),(1279,313),(1275,320),(1263,327),(1248,334)],2)
    if deep:
        base_ledge=safe_s*poly([(1226,340),(1248,331),(1260,324),(1272,316),(1277,314),(1279,317),(1263,329),(1236,341)],2.8)
    return d_edge,d_wedge,base_ledge
q=L-gaussian_filter(L,1.3)
V={}
for number,(ed,wd,ls,deep) in {825:(.75,0,0,False),826:(0,.88,.72,False),827:(.82,.88,.84,False),828:(.84,.93,.95,True)}.items():
    f,h,m=mix_masks(deep)
    z=ed*f*(172+.72*q-L)+wd*h*(143+.60*q-L)+ls*m*(187+.47*q-L)
    out=np.uint8(np.clip(np.rint(rgb+z[...,None]*np.array([1.019,1.,.959])),0,255))
    ch=np.any(out!=rgb,axis=-1);assert not np.any(ch&(other>0));assert not np.any(ch&~((safe_d>0)|(safe_s>0)))
    V[number]=(Image.fromarray(out),ch)
    print(number,int(ch.sum()),int((ch&(safe_d>0)).sum()),int((ch&(safe_s>0)).sum()))
best=int(argv[3]) if len(argv)>3 else 827
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
def crop(i,b):return i.crop((b[0]-O[0],b[1]-O[1],b[2]-O[0],b[3]-O[1]))
def put(m,i,t,x,y,w,h):
    r=min(w/i.width,h/i.height)
    m.paste(i.resize((round(i.width*r),round(i.height*r)),Image.Resampling.BICUBIC),(x,y))
    ImageDraw.Draw(m).text((x+3,y-17),t,fill='#38291f',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14))
pre='PIE_TALON_SOLAPE_Y_ESPESOR_'
box=(1185,267,1290,363)
z=Image.new('RGB',(1260,1008),'#f4ede3')
for i,(t,k) in enumerate([('Original',ref),('690',base)]+[(str(j),x[0]) for j,x in V.items()]+[('50 %',Image.blend(ref,im,.5))]):
    x,y=i%3*420,i//3*336;put(z,k,t,x,y+22,416,179);put(z,crop(k,box),t,x,y+227,415,105)
z.save(pre+'COTEJO.jpg',quality=90,optimize=True)
def marked(im,yt,yb,trace):
    k=crop(im,box).resize((420,384)); dd=ImageDraw.Draw(k)
    pos=lambda x,y:((x-box[0])*4,(y-box[1])*4)
    for x,a,b in zip(measure_x,yt,yb):
        dd.line([pos(x,a),pos(x,b)], fill='#37deeb',width=2)
        dd.text(pos(x+1,b+1),str(b-a),fill='#37deeb')
    dd.line([pos(x,y) for x,y in trace], fill='#ffcd49',width=3)
    return k
m=Image.new('RGB',(936,804),'#f4ede3')
for j,(t,k) in enumerate([('Original',marked(ref,ref_top,ref_low,guide_ref)),('690',marked(base,base_top,base_low,guide_base)),(str(best),crop(im,box)),('Rojo / Changes',crop(red,box))]):
    put(m,k,t,j%2*468,j//2*402+20,445,378)
m.save(pre+'PERFILES.png',optimize=True)
