"""Study split cane ends and short partly occluded platform ties on 690."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
study,proof,masks,texture,edge,legacy,previous=map(Path,sys.argv[1:8])
argv=sys.argv
try:
    sys.argv=[str(previous),str(study),str(proof),str(masks),str(texture),str(edge),str(legacy)]
    g={}
    src=previous.read_text()
    exec(compile(src[:src.index('\nbest=int')],str(previous),'exec'),g)
finally:
    sys.argv=argv
base=g['V'][690][0]; ref=g['ref']; rgb=np.asarray(base,dtype=float)
X,Y,wall,v,z,x,fat,smooth=(g[k] for k in ('X','Y','wall','v','z','x','fat','smooth'))

top=g['top']; A,B,C,D=(g[k] for k in ('A','B','C','D'))
# Deliberate local breaks at layer junctions, against the existing weave.
# (horizontal position, height fraction, length, direction, light strength)
groups=[(911,.42,7,.17,16),(931,.61,9,-.15,20),(948,.45,10,.12,17),
        (977,.57,8,-.16,19),(1158,.48,10,.15,18),(1182,.66,9,.14,15),
        (1210,.54,10,-.17,20),(1240,.43,8,.12,21),(1262,.59,7,-.14,18)]
front=np.zeros_like(Y); rear=np.zeros_like(Y)
for n,(cx,level,span,slope,amp) in enumerate(groups):
    dx=X-cx
    target=front if cx<1000 else rear
    for j in (-1,0,1):
        frac=level+.083*j
        center=frac*fat+slope*dx+.39*np.sin(.39*dx+n)
        dy=z-center
        reach=span*(1-.18*abs(j))+(j*n)%3
        taper=smooth((dx+reach*.56)/2.6)*smooth((reach*.48-dx)/1.9)
        split=np.exp(-.5*((dx-1.6-.81*j)/.83)**2)*np.exp(-.5*((dy-.17)/.55)**2)
        light=np.exp(-.5*((dy+.24)/(.48+.09*(j==0)))**2)
        shade=np.exp(-.5*((dy-.72)/.64)**2)
        target+=taper*amp*(.67*light-.58*shade-.66*split)
        target-=.34*amp*np.exp(-.5*((dx-reach*.45)/.7)**2)*np.exp(-.5*((dy-.17)/.69)**2)
# Motif crosses the existing upper-wall junction once or twice. Root it
# behind the higher fibre instead of continuing it as a row of marks.
join=np.zeros_like(Y)
for cx,h,width,amp in [(944,.52,.70,19),(1216,.47,.86,23),(1268,.43,.69,16)]:
    dx=X-(cx+5.0*v+12.0*v*v)
    edge=smooth((v+.10)/.13)*smooth((h-v)/.15)
    hidden=1-.96*np.exp(-.5*((v-.30)/.048)**2)*(X>cx+1)
    join+=edge*hidden*amp*(np.exp(-.5*((dx+.31)/width)**2)-.82*np.exp(-.5*((dx-1.15)/.9)**2))
# Protect straps and the skin, and keep the upper test in a narrow strip
# immediately above the known wall landmark, away from the contact shadow.
band=smooth((Y-top+1.55)/.85)*smooth((top+.9-Y)/.8)
rgb0=rgb@np.array([.213,.715,.072])
seam=band*(np.maximum.reduce((A,B,C,D))==0)*(rgb0>151)*(rgb0<201)
def make(f,r,j,b):
    vdelta=wall*(f*front+r*rear+j*join)+b*seam*join
    out=np.uint8(np.clip(np.rint(rgb+vdelta[...,None]*np.array([1.025,1.,.945])),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert ch.any() and not np.any(ch&~((wall>0)|(seam>0)))
    assert not np.any(ch&(np.maximum.reduce((A,B,C,D))>0))
    return Image.fromarray(out),ch
recipes={703:(.95,0,0,0),704:(0,.98,0,0),705:(1.3,1.2,0,0),706:(0,0,1.,.9),
         707:(1.,1.,.72,.60),708:(1.46,1.38,1.03,.82)}
V={}
for n,args in recipes.items():
    V[n]=make(*args)
    im,ch=V[n]; m=np.asarray(im)
    print(n,int(ch.sum()),int((ch&(wall==0)).sum()),[round(float(np.median(m[q]@np.array([.213,.715,.072]))),2) for q in (wall>.62,(wall>.62)&(X<1000),(wall>.62)&(X>1175),A>.62)])

best=int(sys.argv[8]) if len(sys.argv)>8 else 708
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SUELA_FIBRAS_PARTIDAS_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('690',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('Punta / Toe',(886,387,978,431)),('Talón / Heel',(1190,316,1294,373))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
