"""Place slit-shaped stitch holes and interrupted strands at the 672 leather join."""
from pathlib import Path
import math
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
# Observation at 7x: dark slits below the broken highlights, spread
# irregularly. The closest point to the existing edge is the shadow root,
# not the centre of a dot painted on the broad face.
B_HOLES=((1120.2,305.8,1122.0,306.8,.87),(1127.1,308.9,1129.4,308.9,1.),
         (1144.7,315.2,1145.8,316.1,.96),(1153.0,319.4,1155.0,319.7,.73),
         (1164.3,326.8,1166.3,328.0,.62),(1169.2,330.1,1170.4,331.1,1.),
         (1179.6,337.8,1181.3,338.0,.84))
D_HOLES=((1272.0,268.2,1271.6,269.8,.60),(1272.2,276.6,1272.0,278.1,.79),
         (1272.2,285.2,1272.0,287,1.),(1270.3,292.8,1270.2,294.5,.75),
         (1266.9,300.0,1266.5,301.7,.92),(1261.9,305.4,1261.2,306.9,.71),
         (1256.9,310.5,1255.5,311.5,.48))
def pattern(mask,hole_specs,depth,sheen,cross):
    out=np.zeros_like(Y)
    for k,(x,y,xx,yy,s) in enumerate(hole_specs):
        p=np.array((x,y)); q=np.array((xx,yy))
        q0=q-p; q0/=np.linalg.norm(q0)
        n=np.array([-q0[1],q0[0]])
        # Elongation is tangential; an abrupt dark mouth meets the thin,
        # turning leather lip. The compressed side is broader and weaker.
        u=(X-x)*q0[0]+(Y-y)*q0[1]
        v=(X-x)*n[0]+(Y-y)*n[1]
        mouth=np.exp(-.5*((u/(.60+.29*s))**2+(v/(.45+.19*s))**2))
        shade=np.exp(-.5*(((u-.26)/1.52)**2+((v-.52)/.74)**2))
        out-=depth*s*(.81*mouth+.36*shade)
        if sheen==0: continue
        path=bez(p,q,.32+.1*math.sin(k))
        ds,t=field(path)
        # No bright ends: the thread disappears back into the hole, with
        # only a partial reflection on the part facing the light.
        arc=smooth((t-.05)/.40)*smooth((.98-t)/.41)
        out+=sheen*s*arc*np.exp(-.5*(ds/.44**2))
        if cross and k in (1,3,5):
            p1=p+.24*(q-p)+.78*n; q1=q-.06*(q-p)-.56*n
            secondary,t1=field(bez(p1,q1,-.28))
            break_at=smooth((abs(t1-.54)-.19)/.17)
            out+=.58*sheen*s*break_at*np.sin(np.pi*t1)**.65*np.exp(-.5*secondary/.41**2)
    return mask*out
V={}
p1=pattern(B,B_HOLES,31,0,False)
p2=pattern(B,B_HOLES,33,18,False)
p3=pattern(B,B_HOLES,38,19,True)
p4=pattern(D,D_HOLES,23,11,False)
p5=pattern(D,D_HOLES,29,12,True)
allowed=np.maximum(B,D)*(A==0)*(C==0)
for k,paint in [(673,p1),(674,p2),(675,p3),(676,p4),(677,p2+p4),(678,p3+p5)]:
    out=np.uint8(np.clip(np.rint(rgb+(allowed*paint)[...,None]),0,255))
    ch=np.any(out!=rgb,axis=-1);assert ch.any() and not np.any(ch&(allowed==0))
    V[k]=Image.fromarray(out),ch
    print(k,int(ch.sum()),int((ch&(D>0)).sum()))
best=int(sys.argv[6]) if len(sys.argv)>6 else 678
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_CORREAS_PERFORACIONES_CANTO_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('672',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('B · Cruce / Crossing',(1082,282,1192,347)),('D · Talón / Heel',(1235,249,1293,331))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('672',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
