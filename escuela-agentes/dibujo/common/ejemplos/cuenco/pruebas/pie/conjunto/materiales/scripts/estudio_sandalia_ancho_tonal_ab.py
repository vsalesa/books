"""Test the measured inner edge of A and the occluded B side."""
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

# A/B/C/D masks and floor remain fixed. Read the native reference first:
# B's broad face turns down where it meets the sole, with a tucked dark
# channel. On D, the brightest surface hugs the heel turn then disappears.
# Assign center lines and width keys for the broad face and side plane
# separately. The geometry is that of our study, not copied from the original.
B=bmask;D=dmask
L=rgb@np.array([.213,.715,.072])
from scipy.ndimage import gaussian_filter

# Read the registered native image at two normal cuts on A:
# y330 inner shadow-to-face x~1062..1068, y360 x~1070..1076.
# The same broad dark rim is ~12–13 px in the study, not 6 px.
# Keep the study outline and put the transition at a comparable *relative*
# depth. B's angled contact shadow starts as a continuous mass, not dots.
A=g['g']['A'] if 'g' in g and 'A' in g['g'] else g['A']
B=g['b_mask']; C=g['C'];D=g['D']
M=A*(np.maximum.reduce((g['B'],C,D))==0)
L=rgb@np.array([.213,.715,.072])
from scipy.ndimage import gaussian_filter
def pulse(q,r):return np.exp(-.5*(q/r)**2)
def ramp(t,l,r,a):return smooth((t-l)/a)*smooth((r-t)/a)
yy=[287,301,317,335,352,368,378]
inner=np.interp(Y,yy,[1042,1047,1052,1054.6,1056.4,1057.4,1058.6])
outer=np.interp(Y,yy,[1080,1086,1090,1098,1104,1106,1097])
w=np.maximum(14,outer-inner)
ix=X-inner; r=ix/w
Azone=M*ramp(Y,291,380,7.5)
dress=np.clip((162-L)/23,0,1.3)
# Replace only the unjustified width of the previous dark strip.
# A softer transition inherits the existing surface instead of blur.
binding=(16+5*pulse(Y-349,16))*pulse(ix-8.6,4.1)*dress
edge_dark=-(13+4*pulse(Y-366,12))*pulse(ix-2.20,1.65)
facelight=15*pulse(r-.37-.08*np.sin(Y*.073),.18)*pulse(Y-342,36)
shade_return=-12*pulse(r-.79,.18)*pulse(Y-351,18)
cross=-8*pulse(Y-(312+.39*(X-1060)),3.9)*pulse(X-1074,16)
cross+=9*pulse(Y-(305+.41*(X-1060)),4.9)*pulse(X-1070,11)
front=Azone*(binding+edge_dark+facelight+shade_return+cross)
# Under A, the B side plane is a short taper and slopes downward.
# Keep the existing B surface outside the immediate overlap.
t=Y-(304+.24*(X-1110))
overlap=B*ramp(X,1100,1147,5.5)*(-23*pulse(t-1.6,3.8)+11*pulse(t+4.0,2.4))
crease=B*ramp(X,1121,1163,8.5)*(-12*pulse(Y-(310+.47*(X-1125)),2.3))
def make(a,b,mode):
    p=a*front+b*(overlap+crease)
    if mode:
        transfer=(5.4*mode*pulse(r-.39,.14)*pulse(Y-363,10)
                  -7.5*mode*pulse(r-.43,.22)*pulse(Y-326,9))
        p+=Azone*transfer
    out=np.uint8(np.clip(np.rint(rgb+p[...,None]*np.array([1.028,1,.947])),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~((Azone>0)|(B>0)))
    assert not np.any(ch&((wall>0)|(C>0)|(D>0)))
    return Image.fromarray(out),ch
recipes={745:(1.00,0,0),746:(1.29,0,0),747:(0,1.05,0),748:(1.04,.92,.75),
         749:(1.14,1.15,.88),750:(.98,1.22,1.34)}
V={}
for n,args in recipes.items():
    V[n]=make(*args);im,ch=V[n]; m=np.asarray(im)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (Azone,B)],
          [round(float(np.median(m[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,A,g['B'],D)])

best=int(sys.argv[9]) if len(sys.argv)>9 else 749
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_ANCHO_TONAL_AB_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('690',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('A · Empeine / Instep',(1022,271,1110,385)),('B · Cruce / Crossing',(1091,282,1164,335))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
