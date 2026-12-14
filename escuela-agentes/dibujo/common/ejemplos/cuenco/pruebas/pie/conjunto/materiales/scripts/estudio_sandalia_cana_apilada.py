"""Build the sole out of stacked longitudinal reed bundles, rather than a grid."""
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
previous_layer=rgb-np.asarray(g['base'],dtype=float)
# The longitudinal axis follows archaeological-style wrapped bundles.
# Each individual bundle begins/ends at a different point. No picture
# pixels from the reference are incorporated.
rng=np.random.default_rng(697)
lengthwise=np.zeros_like(Y)
ties=np.zeros_like(Y)
for row,course in enumerate((.27,.45,.61,.77)):
    u=3.0
    while u<400:
        span=rng.uniform(6,23)
        center=u+.5*span
        d=x-center
        profile=smooth((x-u+.9)/2.3)*smooth((u+span+1.6-x)/2.8)
        ride=.068*np.sin(x*.038+row*.88)+rng.uniform(-.041,.045)
        ride+=.021*np.sin(d*.49+row)
        vert=(v-course-ride)*fat
        width=rng.uniform(.35,.91)
        crest=np.exp(-.5*((vert+.22)/width)**2)
        groove=np.exp(-.5*((vert-.55)/(width*.79+.16))**2)
        split=np.exp(-.5*((vert+.56)/(width*.43+.19))**2)
        undertip=np.exp(-.5*((x-u-span+1.06)/1.20)**2)
        amp=rng.uniform(8.5,20.0)
        lengthwise+=profile*amp*(.76*crest-.84*groove+.15*split-.37*undertip*crest)
        u+=span+rng.uniform(-2.2,2.7)
for join in (17,31,53,64,83,106,121,152,168,209,246,268,292,310,341,359,375,388):
    h=rng.uniform(.23,.55)
    sweep=join+rng.uniform(-10,6)*(v-.4)+.48*np.sin(v*9)
    outer=np.exp(-.5*((x-sweep-.55)/.77)**2)
    inner=np.exp(-.5*((x-sweep+.32)/.54)**2)
    extent=smooth((v-.14)/.16)*smooth((h+.26-v)/.18)
    ties+=rng.uniform(7,15)*extent*(inner-.75*outer)
front=smooth((1000-X)/22); rear=smooth((X-1133)/47)
whole=front+rear
def render(scope,shade,atado,blend):
    q=wall*scope
    delta=q*(shade*lengthwise+atado*ties)
    out=np.uint8(np.clip(np.rint(rgb+delta[...,None]-blend*scope[...,None]*previous_layer*(wall>0)[...,None]),0,255))
    ch=np.any(out!=rgb,axis=-1);assert ch.any() and not np.any(ch&(q==0))
    return Image.fromarray(out),ch
recipes={697:(front,1.05,0,.92),698:(rear,1.05,0,.92),699:(whole,1.05,0,.92),
         700:(front,1.08,1.05,.94),701:(rear,1.21,.99,.94),702:(whole,1.15,.88,.94)}
V={}
for n,args in recipes.items():
    V[n]=render(*args);im,ch=V[n];rgbn=np.asarray(im)
    print(n,int(ch.sum()),[round(float(np.median(rgbn[m] @ np.array([.213,.715,.072]))),2) for m in ((front*wall)>.62,(rear*wall)>.62,wall>.62)])
best=int(sys.argv[8]) if len(sys.argv)>8 else 702
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SUELA_CANA_APILADA_'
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
