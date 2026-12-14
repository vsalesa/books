"""Rebuild light and shadow planes at the sole and on straps B/D."""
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

from scipy.ndimage import distance_transform_edt,gaussian_filter
import ast
top=g['top']; A,B,C,D=(g[k] for k in ('A','B','C','D'))
all_leather=np.maximum.reduce((A,B,C,D))
L=rgb@np.array([.213,.715,.072])
# Observation map before painting: the reference shows a light uneven
# ledge, a narrower interrupted shadow immediately beneath it, then a
# broader side with sections that turn under. B has dark folded segments
# separated by broad wear highlights. No reference pixels are painted in.
def spot(a,b,sx,sy):
    return np.exp(-.5*((X-a)/sx)**2-.5*((Y-b)/sy)**2)
def weight(a,b,t=7):
    return smooth((X-a)/t)*smooth((b-X)/t)
def poly(pts):
    m=Image.new('1',base.size)
    ImageDraw.Draw(m).polygon([(x-876,y-175) for x,y in pts],fill=1)
    return smooth(distance_transform_edt(np.asarray(m))/2.7)
shapes={}
for node in ast.parse(masks.read_text()).body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('front_top','rear_top'):
        shapes[node.targets[0].id]=poly(ast.literal_eval(node.value.args[0]))
assert len(shapes)==2
depth=top-Y
shelf=np.maximum(*shapes.values())*(all_leather==0)*smooth((depth-.30)/1.20)
# Brighten the narrow shelf where it faces the light; preserve the dotted
# seam and place value near the actual junction instead of on top of it.
ledge=(18*spot(950,406,42,16)+12*spot(1002,397,32,14)+15*spot(1194,341,32,17)
       +17*spot(1254,324,33,12))*np.exp(-.5*((depth-4.2)/5.5)**2)
ledge-=10*spot(1090,378,22,12)+9*spot(1247,321,14,9)
# Recompose the side's mass. Give the lower-facing planes fewer highlights
# and group the values along the side; don't invent a dark uniform hem.
bend=.07*np.sin(X*.026)+.033*np.sin(X*.083+.4)
lip=np.exp(-.5*((v-.25-bend)/.091)**2)
turn=np.exp(-.5*((v-.63-bend)/.155)**2)
bottom=np.exp(-.5*((v-.80-bend)/.092)**2)
wide=10*spot(916,410,43,33)+8*spot(1072,378,36,23)+8*spot(1243,342,36,27)
across=(11+wide)*lip-(11+12*spot(970,410,52,24)+9*spot(1245,348,34,29))*turn
across+=9*bottom*(.64+.36*np.cos((X-889)*.04))
# Plane breaks extend across a substantial part of the wall width. 
groups=np.zeros_like(Y)
for a,b,h,p in [(909,942,.44,12),(950,980,.53,-8),(986,1013,.58,9),(1037,1067,.52,-8),
                (1096,1121,.37,11),(1133,1165,.49,-11),(1184,1211,.53,10),(1220,1255,.47,-11),(1260,1287,.49,9)]:
    dy=v-h-.13*np.sin((X-a)*.10)
    groups+=weight(a,b,8)*p*np.exp(-.5*(dy/.15)**2)
# Repaint value planes on B and D before any stitching. Variation is broad
# and asymmetric; light drops into the underside, not a row of stitches.
axis_b=np.interp(X,[1095,1110,1128,1150,1170,1186],[307.8,305.8,308.7,317.7,332.2,342.5])
b_y=Y-axis_b
b_mask=B*(np.maximum.reduce((A,C,D))==0)
d_mask=D*(np.maximum.reduce((A,B,C))==0)
bturn=(23*spot(1127,299,15,8)+12*spot(1152,308,9,10)+11*spot(1171,324,8,7)
       -13*spot(1116,308,16,5)-25*spot(1146,317,10,5)-21*spot(1174,335,9,6))
bturn+=4*np.exp(-.5*((b_y+3.3)/2.4)**2)*weight(1111,1175,12)
dturn=(19*spot(1277,270,5,16)+17*spot(1265,308,13,6)-10*spot(1273,290,7,17)
       -14*spot(1248,323,11,5)-12*spot(1288,298,5,10))
def make(l,w,b,d,j):
    # Keep part of the former grain where it fits the new planes; use a
    # reduced amplitude where it obscures the side's larger transitions.
    remove=.23*j*wall*(L-gaussian_filter(L,1.25))
    p=shelf*l*ledge+wall*w*(across+j*groups)+b*b_mask*bturn+d*d_mask*dturn-remove
    out=np.uint8(np.clip(np.rint(rgb+p[...,None]*np.array([1.028,1.,.945])),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert ch.any() and not np.any(ch&~((wall>0)|(shelf>0)|(b_mask>0)|(d_mask>0)))
    assert not np.any(ch&((A>0)|(C>0)))
    return Image.fromarray(out),ch
recipes={709:(1.,0,0,0,0),710:(0,.95,0,0,.7),711:(0,0,.92,0,0),
         712:(0,0,0,1.15,0),713:(.82,.85,.85,.72,.72),714:(1.05,1.31,1.21,.96,1.05)}
V={}
for n,args in recipes.items():
    V[n]=make(*args)
    im,ch=V[n]; m=np.asarray(im)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (shelf,wall,b_mask,d_mask)],
        [round(float(np.median(m[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,A,B,D)])

# Alternative mass tests: group the cap's light into three broad pieces,
# and let a deeper, localized return identify thickness on B.
for n,shelf_gain,side_gain,b_gain,d_gain in [(715,1.3,1.08,1.15,1.0),(716,1.2,1.04,1.08,1.09)]:
    baseline=np.asarray(V[713][0],dtype=float)
    breaklight=(20*spot(922,404,21,6)+19*spot(1001,395,29,6)
               +21*spot(1214,337,29,7)+22*spot(1271,321,14,8)
               -10*spot(957,405,15,7)-9*spot(1244,331,12,8))
    # A narrow, softer return in the longitudinal side counterbalances
    # rather than erases the visible tread shadow right under the shoe.
    gap=(16*spot(931,413,37,8)+12*spot(1048,401,42,12)+13*spot(1248,346,35,12))
    focal=-16*np.exp(-.5*((b_y+1.05)/1.46)**2)*weight(1129,1161,8)
    d_focal=-9*spot(1255,324,9,5)+11*spot(1267,313,10,6)
    p=shelf*shelf_gain*breaklight+b_mask*b_gain*focal+d_mask*d_gain*d_focal
    if n==715:
        p+=wall*side_gain*gap*np.exp(-.5*((v-.49)/.19)**2)
    else:
        p+=wall*side_gain*gap*(.75*np.exp(-.5*((v-.35)/.085)**2)-.43*np.exp(-.5*((v-.66)/.18)**2))
    arr=np.uint8(np.clip(np.rint(baseline+p[...,None]*np.array([1.028,1.,.945])),0,255))
    ch=np.any(arr!=rgb,axis=-1)
    assert not np.any(ch&~((wall>0)|(shelf>0)|(b_mask>0)|(d_mask>0)))
    assert not np.any(ch&((A>0)|(C>0)))
    V[n]=Image.fromarray(arr),ch
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (shelf,wall,b_mask,d_mask)],
        [round(float(np.median(arr[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,A,B,D)])

best=int(sys.argv[8]) if len(sys.argv)>8 else 716
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_PLANOS_DE_ASIENTO_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('690',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,630),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('Punta / Toe',(884,377,996,432)),('B · Cruce / Crossing',(1091,282,1192,347)),('D y talón / D and heel',(1200,266,1294,370))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
