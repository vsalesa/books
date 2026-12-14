"""Study the curved joins observed at native reference resolution."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont

study,proof,masks,texture,edge,legacy,previous,native=map(Path,sys.argv[1:9])
original_argv=sys.argv
try:
    sys.argv=[str(previous),str(study),str(proof),str(masks),str(texture),str(edge),str(legacy),
              str(previous.with_name('estudio_sandalia_planos_y_trama.py'))]
    g={}
    src=previous.read_text()
    exec(compile(src[:src.index('\nbest=int')],str(previous),'exec'),g)
finally:
    sys.argv=original_argv
base=g['base']; ref0=g['ref']; rgb=np.asarray(base,dtype=float); lighting=np.asarray(g['V'][716][0],dtype=float)
X,Y,wall,v,z,x,fat,smooth,top,shelf,bmask,dmask=(g[k] for k in ('X','Y','wall','v','z','x','fat','smooth','top','shelf','b_mask','d_mask'))


# Affine registration fitted to the older diagnostic crop, measured in
# original-image coordinates. Never used to supply a pixel of the paint.
from scipy.ndimage import map_coordinates
src=Image.open(native).convert('RGB');assert src.size==(1820,864)
y,x=np.indices((259,434),dtype=float)
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=Image.fromarray(np.stack([map_coordinates(np.asarray(src)[...,k],xy,order=1) for k in range(3)],axis=-1))
assert np.corrcoef(np.asarray(ref).ravel(),np.asarray(ref0).ravel())[0,1]>.93
def pulse(q,r):return np.exp(-.5*(q/r)**2)
def ramp(a,b,width):return smooth((X-a)/width)*smooth((b-X)/width)
# The native reference shows oblique short stitches that alternate flat and
# lifted portions. A heavier seam follows the uppermost bundle. Lower faces
# are short, lengthwise and lower contrast; don't erase the woven base.
# Two groups of joined fibers each on fore edge and heel, manually placed.
sets=[
[(902,-.80,5.1,10),(913,-.68,6.1,18),(924,-.85,4.2,15),(937,-.78,5.5,16),(955,-.51,7.2,17),(971,-.85,4.5,14),(989,-.59,6.5,16)],
[(1172,-.81,5.1,13),(1186,-.54,5.2,17),(1204,-.92,4.6,16),(1217,-.66,6.5,12),(1234,-.51,4.7,17),(1249,-.72,6.2,15),(1265,-.83,5.1,14),(1279,-.74,4.7,14)]]
# Prepare the tonal envelope (no smoothing or replacement of old texture).
fz=np.zeros_like(Y);hz=fz.copy()
def draw(coords):
    pack=np.zeros_like(Y); seam=pack.copy()
    for i,(cx,sl,span,gain) in enumerate(coords):
        z0=Y-top; dx=X-cx
        change=.49*dx+.39*np.sin(dx*.43+i)
        # Lead emerges before the edge then curves under the bundle.
        u=X-(cx+sl*z0+.16*np.maximum(z0,0)**2)
        visible=smooth((z0+3.1)/1.22)*smooth((span-z0)/2.2)
        rim_light=pulse(u+.25,.61+.11*(i%3))*pulse(z0-.20,2.1)
        under=pulse(u-1,.88)*pulse(z0-.95,2.45)
        occlude=1-.90*pulse(z0-2.6,.65)*smooth((u+.3)/.55)
        seam+=gain*visible*occlude*(1.12*rim_light-.89*under)
        for j in (0,1):
            band=1.6+j*2.9+.55*np.sin(i*1.6+j)
            length=5.1+(i*3+j)%7
            center=z0-band-.075*dx-.40*np.sin(.39*dx+j)
            frag=smooth((dx+length*.62)/2.9)*smooth((length*.51-dx)/1.85)
            shade=pulse(center-.69,.58+.21*j)
            lit=pulse(center+.30,.53+.14*j)
            pack+=frag*(.83*gain)*(lit-.73*shade-.42*pulse(dx-length*.40,.63)*lit)
    return pack,seam
fz,fs=draw(sets[0]);hz,hs=draw(sets[1])
contact=ramp(895,1007,12)*(-11*pulse(Y-top-.85,.80))
contact+=ramp(1165,1289,10)*(-10*pulse(Y-top-.75,.78))
# A narrow ribbon immediately adjacent to the existing shelf and wall.
# Limit to the shelf mask or interior wall; no skin, outline or shadow edits.
rim=np.maximum(shelf,wall)*(g['all_leather']==0)*smooth((Y-top+3.8)/1.1)*smooth((5.5-(Y-top))/1.3)
Baxis=np.interp(X,[1130,1144,1159,1171,1185],[312,316,324,331,341])
reach=ramp(1139,1183,8)
h=Y-Baxis
Broll=bmask*reach*(15*pulse(h+3.3,1.56)-23*pulse(h-1.10,1.50)+8*pulse(h+.72,1.15))
# The values on B transfer only its isolated previous study (719-like),
# never the previous sole low-pass. A, C and D retain their control.
B0=.70*(lighting-rgb)[...,0]*bmask
def make(f,h,b,c):
    toe=f*wall*fz;heel=h*wall*hz
    joints=rim*(f*fs+h*hs+c*contact)
    paint=toe+heel+joints+b*(Broll+B0)
    out=np.uint8(np.clip(np.rint(rgb+paint[...,None]*np.array([1.019,1.,.945])),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~((rim>0)|(wall>0)|(bmask>0)))
    assert not np.any(ch&((g['A']>0)|(g['C']>0)|(g['D']>0)))
    return Image.fromarray(out),ch
recipes={723:(1.,0,0,0),724:(0,1.,0,0),725:(0,0,1.18,0),726:(.89,.94,.85,.77),727:(1.36,1.20,.95,1.04),728:(1.13,1.13,1.13,.91)}
V={}
for n,args in recipes.items():
    V[n]=make(*args);im,ch=V[n]; m=np.asarray(im)
    print(n,int(ch.sum()),[round(float(np.median(m[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,g['A'],g['B'],g['D'])])

best=int(sys.argv[9]) if len(sys.argv)>9 else 728
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_UNIONES_OBSERVADAS_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('690',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,630),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('Punta / Toe',(884,377,996,432)),('B · Cruce / Crossing',(1091,282,1192,347)),('D y talón / D and heel',(1200,266,1294,370))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
