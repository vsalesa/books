"""Refine thread roots and remove faux pearl highlights from the 657 study."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter, median_filter
study,proof,masks,prior=map(Path,sys.argv[1:5])
args=sys.argv[:]
# Replay the checked-in 657 recipe without the prior layout or output writes.
prior_code=prior.read_text()
argv=sys.argv
try:
    sys.argv=[str(prior),str(study),str(proof),str(masks),'657']
    setup={}
    exec(compile(prior_code[:prior_code.index('best=int')],str(prior),'exec'),setup)
finally:
    sys.argv=argv
base=setup['V'][657][0]; ref=setup['ref']; Y,X=(setup[k] for k in ('Y','X'))
a,b,c,d=(setup[k] for k in ('a','b','c','d'))
bez,field,spot,smooth,pathp=(setup[k] for k in ('bez','field','spot','smooth','pathp'))
rgb=np.asarray(base,dtype=float); L=rgb@np.array([.213,.715,.072])
M=np.maximum.reduce((a,b,d))*(c==0)
# 657's pre-existing string of white dots loses relief when read as literal
# beads. Remove only positive residuals on the mapped D course, not its edge.
trail=[(1272,257),(1275,268),(1278,283),(1275,297),(1268,307),(1259,314),(1248,323)]
p,end=pathp(trail)
d2,_=field(np.array([p(f) for f in np.linspace(0,end,120)]))
glints=np.clip(L-median_filter(L, size=5)-2.5,0,31)
bulbs=glints * np.exp(-.5*d2/(1.9**2)) * d
groups=[
 (a,[(1024,275,1027,273),(1033,272,1037,273),(1041,273,1045,274),(1052,275,1055,278),(1069,301,1071,305),(1064,329,1068,332),(1066,339,1070,343),(1070,352,1071,356),(1071,362,1075,367),(1090,334,1094,336),(1094,342,1096,346),(1099,353,1100,357)]),
 (b,[(1115,304,1119,306),(1121,306,1126,307),(1136,311,1140,313),(1145,315,1148,315),(1154,320,1158,323),(1164,326,1168,331),(1171,334,1175,337)]),
 (d,[(1274,268,1276,273),(1276,276,1278,280),(1276,286,1277,289),(1276,291,1274,295),(1270,301,1267,305),(1264,307,1259,312),(1256,314,1252,318),(1248,320,1246,322)])]
def roots(group, amp, aniso, mode):
    mask,coords=group
    out=np.zeros_like(Y)
    for k,(x,y,xx,yy) in enumerate(coords):
        u=np.array([x,y]);v=np.array([xx,yy]); flip=(-1)**k
        z=bez(u,v,flip*(.54+.14*np.sin(k)))
        dist,where=field(z);cast,_=field(z,(.35,.67))
        arch=.28+.72*np.sin(np.pi*where)**.70
        bright=.38+.62*np.exp(-((where-(.4+.12*np.sin(k)))/.30)**2)
        power=amp*(.76+.24*np.cos(k*1.35))
        if k in (3,6): power*=.52
        out+=power*arch*(bright*np.exp(-.5*dist/.48**2)-.43*np.exp(-.5*cast/.73**2))
        if mode:
            # One anchor is usually shadowed; its lip follows thread obliquity.
            out-=power*(.71*spot(x,y,.62,.56)+.47*spot(xx,yy,.67,.58))
            q=u+.23*(v-u)
            out+=power*.36*spot(*q,.58,.47)
        if aniso and k%4==0:
            # A tapering frayed strand attached to the bridge, not floating.
            q=u+.56*(v-u); n=(v-u)/np.linalg.norm(v-u)
            m=q+n*.82+np.array([-n[1],n[0]])*flip*1.58
            j,t=field(bez(q,m,-.14));out+=power*.37*(1-t)*np.exp(-.5*j/.35**2)
    return mask*out
spec={
 658:(.82,0,0,0,False,False),
 659:(1.05,0,0,0,False,False),
 660:(0,29,26,0,False,False),
 661:(0,35,31,0,True,True),
 662:(.95,32,28,21,True,True),
 663:(1.04,37,29,24,True,True)}
V={}
for n,(atten,aa,bb,dd,fray,anchor) in spec.items():
    delta= -atten*bulbs + sum(roots(g,k,fray,anchor) for g,k in zip(groups,(aa,bb,dd)) if k)
    out=np.uint8(np.clip(np.rint(rgb+((c==0)*delta)[...,None]),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert ch.any() and not np.any(ch&(M==0))
    V[n]=Image.fromarray(out),ch
    print(n,int(ch.sum()),int(np.count_nonzero(ch&(d>0))),[round(float(np.median(out[m>.8]@np.array([.213,.715,.072]))),2) for m in (a,b,d)])
best=int(sys.argv[5]) if len(sys.argv)>5 else 663
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_CORREAS_RAICES_PUNTADA_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('657',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(948,450),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('A · Empeine / Instep',(1004,265,1113,381)),('B · Cruce / Crossing',(1082,282,1192,347)),('D · Talón / Heel',(1235,249,1293,331))]):
    ImageDraw.Draw(m).text((12,row*150+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('657',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*237,row*150+50,237,98,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
