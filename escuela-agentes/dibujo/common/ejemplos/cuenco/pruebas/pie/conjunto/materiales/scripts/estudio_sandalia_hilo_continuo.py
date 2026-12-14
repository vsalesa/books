"""Local 631 study: endpoint-driven stitch geometry and matte wear patches."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt
study,proof,source=map(Path,sys.argv[1:4])
base=Image.open(study).convert('RGB')
ref=Image.open(proof).convert('RGB').crop((3,30,546,354)).resize(base.size,Image.Resampling.LANCZOS)
rgb=np.array(base)
Y,X=np.indices((base.height,base.width),dtype=float);X+=876;Y+=175
box=(876,175,1310,434)
s=source.read_text()
a=s.index('def smooth('); b=s.index('# Brightness curves')
exec(s[a:s.index('# The rear shelf',a)]+s[s.index('a=poly(',a):s.index('allleather=',a)],globals())
def bez(p,q,bend):
    p,q=np.asarray(p,float),np.asarray(q,float); normal=np.array([-(q-p)[1],(q-p)[0]])
    normal/=np.linalg.norm(normal)
    t=np.linspace(0,1,81)[:,None]
    return (1-t)*p+t*q+4*t*(1-t)*bend*normal
def field(path,shift=(0,0)):
    dist=np.full_like(Y,np.inf); where=np.zeros_like(Y)
    for k,(x,y) in enumerate(path+shift):
        dd=(X-x)**2+(Y-y)**2
        where=np.where(dd<dist,k/(len(path)-1),where)
        dist=np.minimum(dd,dist)
    return dist,where
def spot(x,y,sx,sy):
    return np.exp(-.5*((X-x)/sx)**2-.5*((Y-y)/sy)**2)
def stitch(p,q,r,s,factor,mode):
    over=bez(p,q,1.05); under=bez(r,s,-.67)
    # Closest sampled pair determines the crossing; the undershot is
    # interrupted only there, not at a fixed fraction of the bridge.
    dif=over[:,None,:]-under[None,:,:]
    i,j=np.unravel_index(np.argmin(np.sum(dif*dif,axis=-1)),(len(over),len(under)))
    assert np.linalg.norm(dif[i,j])<.19 and 5<j<75,(i,j)
    def strand(path,underpass=None):
        d2,t=field(path); shifted,_=field(path,(.35,.61))
        mid=.40+.60*np.sin(np.pi*t)**.65
        hide=1 if underpass is None else smooth((abs(t-underpass)-.16)/.14)
        lit=.62+.38*np.exp(-((t-.38)/.21)**2)
        return hide*mid*(factor*lit*np.exp(-.5*d2/.52**2)-.29*factor*np.exp(-.5*shifted/.75**2))
    knots=sum(spot(*k,.64,.59) for k in (p,q,r,s))
    return strand(over)+strand(under,None if mode==0 else j/80)*.8-.48*factor*knots
# These endpoints are inset from the reference seam courses of A, not from
# the nominal centre of the strap. Both arcs use those entry / exit points.
pairs=[((1063.7,323.0),(1069.5,327.6),(1067.8,322.4),(1065.2,328.2)),
       ((1067.6,340.8),(1073.3,345.4),(1071.1,340.6),(1069.1,346.2)),
       ((1090.9,338.0),(1096.1,343.6),(1094.9,338.3),(1091.5,344.6))]
def stitches(factor,mode,all_):
    return a*sum(stitch(*points,factor*(1-.12*k),mode)
                 for k,points in enumerate(pairs[:3 if all_ else 2]))
def matt(mask,specs):
    total=np.zeros_like(Y); grain=0*Y
    for x,y,ln,w,angle,amp,phase in specs:
        t=math.radians(angle);u=(X-x)*math.cos(t)+(Y-y)*math.sin(t)
        v=-(X-x)*math.sin(t)+(Y-y)*math.cos(t)
        v-=.05*u*u
        edge=(.22*np.sin(u*.87+phase)+.12*np.sin(u*1.9+phase))
        rim=np.abs(v/w)-edge
        area=np.exp(-.5*(u/ln)**4)*smooth((1.36-rim)/.7)
        soft=np.exp(-.5*((v/w+.45)/.75)**2)*area
        lit=smooth((np.sin(u*1.07+phase)-.02)/.82)*np.exp(-.5*((v/w+.71-edge)/.22)**2)*area
        total+=amp*(.67*soft-.34*area+.32*lit)
        grain+=area*(np.sin(X*1.78-Y*1.19)+.65*np.cos(X*.31+Y*2.15+phase))
    return mask*(np.clip(total,-22,27)+1.55*grain)
B=matt(b,[(1118,295,8,3.8,15,34,2),(1135,302,8,4,34,39,4),(1150,310,5,3.5,33,20,2),(1165,323,6,3.7,46,33,9)])
D=matt(d,[(1274,274,9,3.7,83,27,3),(1273,293,9,4.2,116,41,7),(1260,311,7,3.8,142,38,5),(1248,323,5,2.4,153,15,1)])
A=matt(a,[(1058,305,5,3.4,66,21,5),(1078,332,8,5.1,78,27,6),(1085,352,7,5.7,65,41,1),(1082,367,6,5.2,71,44,4)])
V={}
for n,t in {643:stitches(33,0,False),644:stitches(42,1,False),645:stitches(47,1,True),646:B,647:D,648:1.04*B+1.12*D,649:stitches(47,1,True)+B+D,650:stitches(51,1,True)+1.22*B+1.25*D+A}.items():
    im=np.uint8(np.clip(np.rint(rgb.astype(float)+t[...,None]),0,255)); ch=np.any(im!=rgb,axis=-1)
    assert ch.any() and not np.any(ch&(np.maximum.reduce((a,b,d))==0)) and not np.any(ch&(c>0))
    V[n]=Image.fromarray(im),ch
    print(n,int(ch.sum()),[round(float(np.median(im[m>.8]@np.array([.213,.715,.072]))),2) for m in (a,b,d)])
best=int(sys.argv[4]) if len(sys.argv)>4 else 650
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_CORREAS_HILO_CONTINUO_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('631',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(948,450),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('A · Empeine / Instep',(1004,265,1113,381)),('B · Cruce / Crossing',(1082,282,1192,347)),('D · Talón / Heel',(1235,249,1293,331))]):
    ImageDraw.Draw(m).text((12,row*150+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('631',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*237,row*150+50,237,98,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
