"""Replace only the terminal sole-weave zones with irregular, turning bundles."""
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
X,Y,wall,v,z,x,smooth=(g[k] for k in ('X','Y','wall','v','z','x','smooth'))
previous_layer=rgb-np.asarray(g['base'],dtype=float)
# Map bending directions independently at each end. The central course
# stays unchanged. Uneven packet spacing shifts both yarn families.
front=smooth((981-X)/25)
back=smooth((X-1130)/55)
enter=front+back
u0=(x+.68*z)/7.0
v0=(.26*x-1.42*z)/4.3
u=u0+(front*(-.092*z*x/31+.52*z)+back*(.20*z+.30*np.sin(x*.063)))/2.8
w=v0+front*(.34*z-.46*np.sin(x*.073))+back*(-.31*z+.39*np.sin(x*.093))
def geometry(t):
    return t+.17*np.sin(t*.61)+.14*np.sin(t*1.52+.55)
u,w=geometry(u),geometry(w)
i,j=np.rint(u),np.rint(w)
a,b=u-i,w-j
a0=.73+.27*np.sin(i*1.21+j*.66)
b0=.67+.33*np.cos(j*2.83+i*.42)
# Raised widths, shorter frayed passages, and underpasses occur in groups
# rather than monotonically. Preserve the opposite direction at crosses.
wa=.086+.094*(.5+.5*np.sin(i*1.63+j*.72))
wb=.10+.092*(.5+.5*np.cos(j*2.13+i*.8))
is_a=(np.mod(i+j,2)==0)
oa=1-.91*np.exp(-.5*(b/.26)**2)*(~is_a)
ob=1-.89*np.exp(-.5*(a/.27)**2)*is_a
fa=oa*a0*(15.7*np.exp(-.5*((a+.051)/wa)**2)-12.3*np.exp(-.5*((a-.15)/(wa+.053))**2))
fb=ob*b0*(14.3*np.exp(-.5*((b+.074)/wb)**2)-11.2*np.exp(-.5*((b-.16)/(wb+.034))**2))
dead_a=np.exp(-.5*((b-.31)/.17)**2)*np.exp(-.5*(a/.19)**2)*(np.mod(i+3*j,6)==0)
dead_b=np.exp(-.5*((a+.33)/.15)**2)*np.exp(-.5*(b/.16)**2)*(np.mod(j+2*i,9)==0)
var=fa+fb-7*dead_a-5*dead_b
# A broad value feather stops the new work from joining at a visible seam.
V={}
for n,scope,gain,replace in [(691,front,1,.75),(692,back,1,.85),(693,back,1.35,.96),(694,enter,1.07,.82),(695,enter,1.39,.92),(696,enter,1.19,.99)]:
    q=wall*scope
    out=np.uint8(np.clip(np.rint(rgb+(q*(gain*var))[...,None]-replace*scope[...,None]*previous_layer*(wall>0)[...,None]),0,255))
    ch=np.any(out!=rgb,axis=-1);assert ch.any() and not np.any(ch&(q==0))
    V[n]=Image.fromarray(out),ch
    print(n,int(ch.sum()),[round(float(np.median(out[m] @ np.array([.213,.715,.072]))),2) for m in ((front*wall)>.62,(back*wall)>.62,wall>.62)])
best=int(sys.argv[8]) if len(sys.argv)>8 else 696
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SUELA_HACES_IRREGULARES_'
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
