"""Repaint the supporting leather edge before drawing stitches, on B and D."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter,map_coordinates
study,proof,masks,prior=map(Path,sys.argv[1:5])
src=prior.read_text()
prefix=src[:src.index('best=int')]
loop='for k,alpha,s,cross,mat,indices in recipes:'
assert prefix.count(loop)==1
pglobals={}
arg=sys.argv
try:
    sys.argv=[str(prior),str(study),str(proof),str(masks),'657']
    exec(compile(prefix.replace(loop,loop.replace('recipes:','recipes[-1:]:')),str(prior),'exec'),pglobals)
finally:
    sys.argv=arg
base=pglobals['V'][657][0]; ref=pglobals['ref']
X,Y=(pglobals[k] for k in ('X','Y')); a,b,c,d=(pglobals[k] for k in ('a','b','c','d'))
bez,field,spot,smooth,pathp=(pglobals[k] for k in ('bez','field','spot','smooth','pathp'))
rgb=np.asarray(base,dtype=float); L=rgb@np.array([.213,.715,.072])
# Positive distance leads from the leather face toward its turned edge.
Baxis=np.interp(X,[1107,1118,1132,1145,1158,1170,1181],[305.8,306.6,309.7,315.2,322.2,332.2,339.7])
Daxis=np.interp(Y,[249,258,269,282,296,305,314,322,327],[1269.2,1271.6,1274.7,1277.9,1275.9,1269.4,1259.2,1251.0,1244.8])
b0=Y-Baxis;d0=Daxis-X
local=L-gaussian_filter(L,1.30)
def within(x,left,right):
    return smooth((x-left)/6)*smooth((right-x)/7)
def edge(mask,axis,along,extent,dy,dx,is_heel):
    taper=within(along,*extent)
    g=smooth((axis+4.0)/2.5)*smooth((5.5-axis)/2.15)*taper*mask
    # Replace the whole former stitch substrate. Sample the neighbouring
    # plane of OUR study, not its brightest pixels or the original illustration.
    q=map_coordinates(L,[np.clip(Y-175+dy,0,L.shape[0]-1),np.clip(X-876+dx,0,L.shape[1]-1)],order=1)
    fill=gaussian_filter(q,1.10)
    turn=9*np.exp(-.5*((axis+1.6)/(1.46+.33*np.cos(along*.34)))**2)
    shadow=-15*np.exp(-.5*((axis-2.85)/(1.17+.28*np.sin(along*.42)))**2)
    accent=(np.sin(along*.195+1)+.67*np.sin(along*.57))*(4.7 if is_heel else 3.2)
    # Highlights are partial lips, not an uninterrupted white pinstripe.
    lit=(1.9+5*smooth((np.sin(along*.43)+.4)/1.2))*np.exp(-.5*((axis+.15)/.70)**2)
    retexture=.26*np.clip(local,-8,6)
    return g*(fill-L+turn+shadow+accent+lit+retexture)
B=edge(b,b0,X,(1106,1186),-4.1,-.38,False)
D=edge(d,d0,Y,(248,327),-.24,4.0,True)
def ink(mask,coords,amount,bristle=False):
    out=np.zeros_like(Y)
    for k,(x,y,xx,yy) in enumerate(coords):
        u=np.array([x,y]);v=np.array([xx,yy])
        path=bez(u,v,(-1)**k*(.52+.22*math.sin(k)))
        dist,t=field(path);shift,_=field(path,(.35,.55))
        f=amount*(.63+.37*math.cos(.78*k+.53))
        baseline=.24+.76*np.sin(np.pi*t)**.54
        sheen=.55+.45*np.exp(-((t-.52)/.31)**2)
        out+=f*(baseline*(sheen*np.exp(-.5*dist/.48**2)-.35*np.exp(-.5*shift/.73**2))-.64*spot(*u,.70,.55)-.44*spot(*v,.72,.56))
        if bristle and k%3==1:
            t0=(u+v)*.5
            v0=v-u;no=np.array([-v0[1],v0[0]])/np.linalg.norm(v0)
            q,tt=field(bez(t0,t0+1.44*no+.26*v0,.10))
            out+=.41*f*(1-tt)*np.exp(-.5*q/.38**2)
    return out*mask
pb=[(1114,304.5,1118,305.8),(1121.8,305.4,1126.7,308.7),(1131.0,307.4,1134.3,309.8),(1140.2,312.1,1145.1,314.7),(1150.7,316.6,1154.7,320.3),(1157.2,320.2,1162.6,323.8),(1167.2,327.5,1170.5,332.8),(1175.3,333.5,1179.2,337.4)]
pd=[(1271.1,258,1272.5,262),(1273.7,267,1274.1,271.5),(1275.0,275,1277.4,278),(1277.3,283.1,1276.6,287.3),(1276.3,291.7,1275.1,296.1),(1272.5,300.6,1269.7,304.5),(1268,307.6,1263.1,311.2),(1260.5,314,1255.5,316.4),(1254.7,320,1250.1,321.8)]
bt=ink(b,pb,31.,True);dt=ink(d,pd,37.,True)
# Second observation at 7x: the old white pearls are roughly 5–10 px
# inward of the first estimate. Rebuild that actual track with broad
# neighbouring leather values, then introduce the quieter attached seam.
real=np.interp(Y,[254,260,266,273,282,290,295,300,306,310,317],
               [1269.5,1270.3,1269.7,1269.5,1269.5,1268.1,1266,1263.1,1258.1,1255.0,1249.8])
dist=X-real
spread=3.0+.45*np.sin(Y*.23)
empty=np.exp(-.5*(dist/spread)**4)*within(Y,253,316)*d
q=map_coordinates(L,[np.clip(Y-175-.4,0,L.shape[0]-1),np.clip(X-876+4.4,0,L.shape[1]-1)],order=1)
level=gaussian_filter(q,1.05)+1.4*np.sin(Y*.37)+.19*np.clip(local,-6,4)
rep=empty*(level-L)
heelquiet=[(1271,266,1272,270),(1271,273,1271.6,277.3),(1272.5,281,1271.9,285.2),(1271.8,290,1270.2,294),(1269.2,297.3,1267.1,300.2),(1264.7,304.5,1260.9,307.2),(1259.3,308.7,1255.7,311.5)]
hq=ink(d,heelquiet,29,True)
V={};recipes=[
 (664,B),(665,D),(666,B+D),
 (667,B+D+bt),(668,B+D+.95*dt),(669,B+D+1.04*bt+1.02*dt),
 (670,rep),
 (671,rep+hq),
 (672,rep+1.12*hq+.56*B+.85*bt)]
M=np.maximum(b,d)*(a==0)*(c==0)
for k,paint in recipes:
    out=np.uint8(np.clip(np.rint(rgb+(M*paint)[...,None]),0,255))
    ch=np.any(out!=rgb,axis=-1);assert ch.any() and not np.any(ch&(M==0))
    V[k]=Image.fromarray(out),ch
    print(k,int(ch.sum()),[round(float(np.median(out[m>.8]@np.array([.213,.715,.072]))),2) for m in (b,d)])
best=int(sys.argv[5]) if len(sys.argv)>5 else 672
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_CORREAS_CANTOS_COSIDO_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('657',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('B · Cruce / Crossing',(1082,282,1192,347)),('D · Talón / Heel',(1235,249,1293,331))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('657',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
