"""631: continuous seam study, separate relief and variegated leather surface."""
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
    over=bez(p,q,.39); under=bez(r,s,-.26)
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
from scipy.ndimage import gaussian_filter
# Paths map the two margins as projected on the study. Match observed
# variation in reference cadence; do not copy texture from reference pixels.
routes=[
 (a,[(957,303),(983,290),(1013,277),(1040,268),(1064,275),(1077,294),(1087,322),(1096,349),(1100,366)],4.7,23),
 (a,[(948,310),(979,302),(1009,296),(1038,294),(1052,302),(1059,324),(1066,349),(1070,365),(1071,375)],4.5,26),
 (b,[(1106,305),(1126,307),(1144,313),(1161,323),(1175,334)],4.6,22),
 (d,[(1270,253),(1275,268),(1278,283),(1274,295),(1265,308),(1252,321)],5.2,21)]
def pathp(pts):
    pts=np.asarray(pts,float)
    lens=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=-1))]
    return lambda v: np.array([np.interp(v,lens,pts[:,i]) for i in (0,1)]), lens[-1]
def thread(route, idx, contrast, scale, crossed):
    mask,pts,spacing,power=route;output=np.zeros_like(Y)
    p,L=pathp(pts);z=3.;k=0
    while z<L-3:
        s=spacing*scale*(1+.18*math.sin(1.7*k+.8*idx)+.10*math.sin(2.98*k))
        v=p(z+.9)-p(z-.9);v/=np.linalg.norm(v); normal=np.array([-v[1],v[0]])
        # Shadow suppresses a stitch; anchors continue the route through it.
        light=.72+.28*math.cos(.85*k+.25*idx)
        if (idx==0 and 101<z<132) or (idx==1 and 111<z<124) or (idx==2 and k in (3,7)):
            light*=.34
        z1=z+s*.71;st=p(z)-normal*.85;ed=p(min(z1,L))+normal*.76
        w=.42+(.14 if k%4==0 else .03);f=power*contrast*light
        if crossed and k%4==1:
            w=.54
            output+=stitch(st,ed,p(z+.5)+normal*.85,p(z1-.3)-normal*.77,f*1.05,1)
        else:
            d2,t=field(bez(st,ed,.45+.25*math.sin(k)));sd2,_=field(bez(st,ed,.62),(.36,.67))
            arch=.28+.72*np.sin(np.pi*t)**.72
            glint=.56+.44*np.exp(-((t-.38)/.3)**2)
            output+=f*(arch*(glint*np.exp(-d2/(2*w*w))-.45*np.exp(-sd2/1.26))
                       -.41*(spot(*st,.62,.52)+spot(*ed,.62,.52)))
        z+=s;k+=1
    return mask*output
rng=np.random.default_rng(651)
noise=rng.normal(size=Y.shape)
def n(scale):
    v=gaussian_filter(noise,scale)
    return v/v.std()
fine=n(.43);med=n(1.18);coarse=n(3.75)
def face(mask,lobes):
    f=np.zeros_like(Y)
    for x,y,sx,sy,g in lobes:
        f+=g*spot(x,y,sx,sy)
    strength=np.clip(.57+.14*n(6.6)+.08*med,.13,1.3)
    return mask*(f+strength*(3.25*fine+6.6*med+3.4*coarse))
a_mat=face(a,[(980,299,14,4,-12),(1004,289,16,6,12),(1042,270,9,6,9),(1048,289,10,7,-13),(1069,312,8,13,9),(1079,333,7,9,-14),(1085,346,10,6,14),(1081,361,8,7,-10),(1091,368,6,9,9)])
b_mat=face(b,[(1110,297,7,3,7),(1123,300,9,4,-8),(1136,298,8,4,8),(1140,310,6,3,-7),(1154,312,5,4,9),(1166,322,7,4,-9),(1177,326,4,3,8)])
d_mat=face(d,[(1273,257,4,6,8),(1276,269,4,6,-5),(1273,279,7,4,7),(1279,292,5,6,-9),(1272,299,6,4,13),(1259,308,7,4,-5),(1250,319,7,4,7)])
# Broken pores and shallow creases follow local orientation, rather than a
# single filter over the canvas. The bright lip stays weaker than the groove.
def creases(mask, regions):
    result=np.zeros_like(Y)
    for x,y,sx,sy,rot,count in regions:
        for i in range(count):
            u,v=rng.normal(size=2)*[sx,sy]
            phase=rng.uniform(-.35,.35)+math.radians(rot)
            tx=math.cos(phase);ty=math.sin(phase)
            wobble=rng.uniform(-.05,.05)
            j=(X-(x+u))*tx+(Y-(y+v))*ty
            k=-(X-(x+u))*ty+(Y-(y+v))*tx+wobble*j*j
            extent=rng.uniform(.65,3.8);depth=rng.uniform(3.2,12.5)
            term=np.exp(-.6*(j/extent)**4)
            result+=depth*term*(.62*np.exp(-.5*((k+.55)/.43)**2)-np.exp(-.5*(k/.40)**2))
    return mask*result
detail=(creases(a,[(980,299,14,4,-21,18),(1013,284,13,5,-31,17),(1042,273,10,5,21,17),(1061,301,7,9,65,21),(1075,328,9,9,61,23),(1085,350,7,10,67,24),(1081,367,7,6,42,14)])+
        creases(b,[(1120,298,9,3,19,23),(1146,310,9,4,35,23),(1165,325,7,3,47,19)])+
        creases(d,[(1274,275,4,8,87,17),(1277,293,4,7,108,19),(1260,310,7,6,140,21)]))
M=np.maximum.reduce((a,b,d))*(c==0)
V={}; recipes=[
 (651,1,1,False,0, [0,1]),
 (652,1,1,False,0, [2,3]),
 (653,1,.97,True,0, [0,1,2,3]),
 (654,0,1,False,1.2,[]),
 (655,.86,1.1,True,.86,[0,1,2,3]),
 (656,1.07,1.12,True,1.35,[0,1,2,3]),
 (657,1.22,1.02,True,.75,[0,1,2,3])]
for k,alpha,s,cross,mat,indices in recipes:
    stitches=sum(thread(routes[i],i,alpha,s,cross) for i in indices) if indices else 0
    wear=mat*(a_mat+b_mat+d_mat)
    if k==657: wear+=1.17*detail
    # Corrections partly neutralize faux scratches and keep texture/sheen distinct.
    res=rgb.astype(float)-gaussian_filter(rgb.astype(float),(1.05,1.05,0))
    im=np.uint8(np.clip(np.rint(rgb.astype(float)+M[...,None]*((stitches+wear)[...,None]-.24*mat*res)),0,255))
    ch=np.any(im!=rgb,axis=-1)
    assert ch.any() and not np.any(ch&(M==0))
    V[k]=Image.fromarray(im),ch
    print(k,int(ch.sum()),[round(float(np.median(im[m>.8]@np.array([.213,.715,.072]))),2) for m in (a,b,d)])
best=int(sys.argv[4]) if len(sys.argv)>4 else 657
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_CORREAS_RITMO_COSTURA_'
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
