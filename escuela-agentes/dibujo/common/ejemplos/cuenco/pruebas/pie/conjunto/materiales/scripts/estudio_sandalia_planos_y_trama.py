"""Repaint broad leather planes and interleaved cane bundles on the 672 study."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
study,proof,masks,texture,edge=map(Path,sys.argv[1:6])
code=edge.read_text()
argv=sys.argv
try:
    sys.argv=[str(edge),str(study),str(proof),str(masks),str(texture)]
    g={}
    exec(compile(code[:code.index('\nbest=int')],str(edge),'exec'),g)
finally:
    sys.argv=argv
base=g['V'][672][0]; ref=g['ref']; X,Y=(g[k] for k in ('X','Y'))
A,B,C,D=(g[k] for k in ('a','b','c','d'))
spot,smooth=(g[k] for k in ('spot','smooth'))
# The checked-in 618 silhouette supplies wall landmarks, without sampling
# the reference and without executing the legacy script.
import ast
nodes=ast.parse(Path(sys.argv[6]).read_text()).body
geo={k:ast.literal_eval(node.value) for node in nodes if isinstance(node,ast.Assign)
     for k in (t.id for t in node.targets if isinstance(t,ast.Name))
     if k in ('xk','upper_y','lower_y')}
rgb=np.asarray(base,dtype=float); L=rgb@np.array([.213,.715,.072])
surface=np.maximum.reduce((A,B,C,D))
top=np.interp(X,geo['xk'],geo['upper_y']); bot=np.interp(X,geo['xk'],geo['lower_y'])
fat=np.maximum(3,bot-top); v=(Y-top)/fat
wall=smooth((v-.09)/.16)*smooth((.95-v)/.18)*smooth((X-889)/8)*smooth((1290-X)/7)*(surface==0)
a=A*(np.maximum.reduce((B,C,D))==0)
# 3 masses, with a bright shoulder and a softer turning plane. Avoid
# exactly parallel bands by changing the broad support of each mass.
turn_a=(17*spot(1020,283,31,9)+16*spot(1050,287,18,14)
        +12*spot(1069,321,11,15)-18*spot(1094,346,8,19)-13*spot(1084,370,15,8)
        -11*spot(984,305,24,7))
turn_b=(21*spot(1033,281,24,13)+19*spot(1072,335,11,27)
        -21*spot(1098,350,7,23)-13*spot(1061,362,7,14)-12*spot(1000,301,38,7))
# Map the two crossing fibres in the flattened side plane. The alternate
# ordering is calculated from their intersections. Edges and longitudinal
# endpoint breaks are varied smoothly, not a tiled square noise texture.
x=X-889
z=v*fat
phase=.36*np.sin(x*.058)+.48*np.sin(x*.021+.8)
u=(x*(.96+.03*np.cos(x*.026))+.74*z+phase)/6.7
w=(.28*x-1.54*z+.47*np.sin(x*.13)+.6*phase)/4.3
j=np.rint(u); k=np.rint(w)
du=u-j; dw=w-k
is_u=(np.mod(j+k,2)==0)
first=np.exp(-.5*(du/.25)**2)
second=np.exp(-.5*(dw/.26)**2)
u_in=np.exp(-.5*(dw/.32)**2);w_in=np.exp(-.5*(du/.32)**2)
over_u=(1-.90*u_in*(~is_u));over_w=(1-.90*w_in*is_u)
au=.70+.30*np.sin(j*1.71+k*1.31)
aw=.63+.37*np.cos(k*2.08-j*.45)
fibre_u=over_u*au*(12.5*np.exp(-.5*((du+.087)/.122)**2)-11.1*np.exp(-.5*((du-.18)/.12)**2))
fibre_w=over_w*aw*(10.8*np.exp(-.5*((dw+.12)/.12)**2)-8.7*np.exp(-.5*((dw-.18)/.12)**2))
end_u=np.exp(-.5*((dw-.36)/.12)**2)*(first)*(np.mod(j+2*k,7)==0)
end_w=np.exp(-.5*((du+.34)/.16)**2)*(second)*(np.mod(k+3*j,6)==0)
weave=(fibre_u+fibre_w-5*end_u+6*end_w)
# The contact shadow under the platform and the outside silhouette remain
# exactly unchanged; energy is confined to the two materials.
allowed=(a>0)|(wall>0)
recipes=[(685,.80*turn_a*a),(686,turn_b*a),(687,.75*weave*wall),
         (688,1.15*weave*wall),(689,.80*turn_a*a+1.00*weave*wall),
         (690,.66*turn_b*a+1.37*weave*wall)]
V={}
for n,t in recipes:
    out=np.uint8(np.clip(np.rint(rgb+t[...,None]),0,255))
    ch=np.any(out!=rgb,axis=-1);assert ch.any() and not np.any(ch&~allowed)
    V[n]=Image.fromarray(out),ch
    print(n,int(ch.sum()),int((ch&(wall>0)).sum()),[round(float(np.median(out[m>.62] @ np.array([.213,.715,.072]))),2) for m in (wall,A)])
best=int(sys.argv[7]) if len(sys.argv)>7 else 690
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_PLANOS_TRAMA_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('672',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('A · Empeine / Instep',(988,257,1108,379)),('Suela central / Midsole',(971,371,1113,432))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('672',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
