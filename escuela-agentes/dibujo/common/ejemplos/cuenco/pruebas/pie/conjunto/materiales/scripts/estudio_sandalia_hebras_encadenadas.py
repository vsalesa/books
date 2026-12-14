"""Reproducible, endpoint-anchored long stitch groups on straps A and B."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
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
bez,field,spot,smooth=(g[k] for k in ('bez','field','spot','smooth'))
rgb=np.asarray(base,dtype=float)
# Each span starts/ends at a marked join. Gaps between pairs run behind
# the leather; they are not pale lines connecting the visible spans.
A_RUNS=(((1060.3,315.7),(1066.4,322.2),.87,1.05),((1066.5,325.7),(1070.5,330.6),.48,-.76),
        ((1067.8,341.7),(1072.3,346.4),.84,.68),((1071.6,348.6),(1073.3,354.1),.68,-.58),
        ((1092.4,335.1),(1096.1,340.7),.76,.66),((1098.1,345.6),(1099.7,351.1),.59,-.76))
B_RUNS=(((1119.9,305.8),(1126.0,308.7),.88,.75),((1127.1,309.1),(1131.0,310.8),.54,-.48),
        ((1143.0,313.3),(1150.7,318.7),.78,.98),((1151.9,319.2),(1156.7,322.5),.49,-.65),
        ((1162.2,325.5),(1168.7,329.4),.77,.68),((1169.8,330.8),(1174.6,334.3),.66,-.81))
def span(p,q,amp,curve,width,cross):
    p,q=np.asarray(p,dtype=float),np.asarray(q,dtype=float)
    path=bez(p,q,curve)
    ds,t=field(path); shadow,_=field(path,(.3,.52))
    arch=np.sin(np.pi*t)**.76
    power=(.48+.52*np.exp(-((t-.45)/.21)**2))
    out=amp*arch*(power*np.exp(-ds/(2*width**2))-.43*np.exp(-shadow/(2*(width+.18)**2)))
    out-=amp*(.58*spot(*p,.87,.58)+.65*spot(*q,.82,.59))
    if cross:
        v=q-p;n=np.array([-v[1],v[0]])/np.linalg.norm(v)
        r=p+.22*v+.64*n;s=p+.72*v-.73*n
        under=bez(r,s,-.24)
        dd,tt=field(under)
        # Determine the occlusion from the two actual paths.
        i,j=np.unravel_index(np.argmin(np.sum((path[:,None,:]-under[None,:,:])**2,axis=-1)),(len(path),len(under)))
        occlude=smooth((abs(tt-j/(len(under)-1))-.14)/.16)
        out+=.58*amp*occlude*np.sin(np.pi*tt)**.7*np.exp(-dd/(2*.42**2))
    return out
def chain(specs,gain,width,crosses):
    return sum(span(p,q,amp*gain,curve,width,k in crosses) for k,(p,q,amp,curve) in enumerate(specs))
V={}
a1=chain(A_RUNS,33,.52,(1,4))
b1=chain(B_RUNS,36,.57,())
b2=chain(B_RUNS,40,.64,(0,2,4))
a2=chain(A_RUNS,39,.63,(0,2,4))
allowed=np.maximum(A,B)*(C==0)*(D==0)
pairs=((679,a1*A),(680,b1*B),(681,b2*B),(682,a1*A+b1*B),(683,a2*A+b2*B),(684,.88*a2*A+.72*b2*B))
for k,paint in pairs:
    out=np.uint8(np.clip(np.rint(rgb+(allowed*paint)[...,None]),0,255))
    ch=np.any(out!=rgb,axis=-1);assert ch.any() and not np.any(ch&(allowed==0))
    V[k]=Image.fromarray(out),ch
    print(k,int(ch.sum()),int((ch&(A>0)).sum()),int((ch&(B>0)).sum()))
best=int(sys.argv[6]) if len(sys.argv)>6 else 683
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_CORREAS_HEBRAS_ENCADENADAS_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('672',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('B · Cruce / Crossing',(1082,282,1192,347)),('A · Empeine / Instep',(1044,291,1113,381))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('672',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
