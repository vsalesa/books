"""Test matte footprints and short stitch highlights separately on leather straps B/D."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont


study,proof,masks,texture,edge,legacy,previous,native=map(Path,sys.argv[1:9])
original_argv=sys.argv
try:
    sys.argv=[str(previous),str(study),str(proof),str(masks),str(texture),str(edge),str(legacy),
              str(previous.with_name('estudio_sandalia_planos_de_asiento.py')),str(native)]
    g={}
    src=previous.read_text()
    exec(compile(src[:src.index('\nbest=int')],str(previous),'exec'),g)
finally:
    sys.argv=original_argv
base=g['V'][736][0]; ref=g['ref']; rgb=np.asarray(base,dtype=float)
X,Y,wall,shelf,B,D=(g[k] for k in ('X','Y','wall','shelf','Brough','Drough'))
smooth,pulse,dk,k=(g[x] for x in ('smooth','pulse','dk','k'))
A,C=(g['g'][x] for x in ('A','C'))

# From the native reference: the rough side extends onto the illuminated
# surface and interrupts highlights. Short threads cross the seam at an
# angle, with broader dark holes and thinner, lighter exposed spans.
from scipy.ndimage import gaussian_filter
def facet(points,blur):
    m=Image.new('L',base.size)
    ImageDraw.Draw(m).polygon([(x-876,y-175) for x,y in points],fill=255)
    return gaussian_filter(np.asarray(m)/255.,blur)
Bzones=[
 ([(1112,301),(1121,298),(1129,302),(1134,302),(1131,308),(1125,307),(1118,309)],.82,13),
 ([(1132,303),(1139,304),(1143,301),(1150,307),(1155,311),(1151,315),(1143,314),(1142,312)],.75,18),
 ([(1154,310),(1160,312),(1164,312),(1173,321),(1170,326),(1164,322),(1160,320)],.60,17),
 ([(1172,324),(1177,326),(1184,335),(1187,341),(1181,338),(1176,332)],.63,13)]
Dzones=[
 ([(1270,253),(1275,260),(1279,266),(1280,277),(1276,273),(1272,273),(1272,265)],.84,10),
 ([(1276,278),(1281,276),(1286,288),(1286,299),(1283,303),(1278,301),(1276,291)],.92,16),
 ([(1270,299),(1274,301),(1280,302),(1275,311),(1269,313),(1264,320),(1258,321),(1258,314)],.73,15),
 ([(1250,318),(1255,318),(1256,323),(1248,329),(1240,326),(1245,322)],.69,10)]
L=rgb@np.array([.213,.715,.072])
local=L-gaussian_filter(L,1.10)
def wear(zones,side,mask):
    p=np.zeros_like(Y)
    for i,(pts,sigma,amp) in enumerate(zones):
        f=facet(pts,sigma)
        pressure=np.clip((L-(154 if side==0 else 149))/28,0,1.40)
        # Reweight the existing grain only in the worn zones and leave
        # dark turning shadows already present in the base untouched.
        orient=(X*.32+Y*.64+np.sin(X*.15+Y*.20)*.87) if side==0 else (X*.52-Y*.45+np.sin(X*.19-Y*.22)*.69)
        dry=(.65*np.sin(orient+i)+.35*np.sin(orient*1.95-i))
        p+=f*(-amp*pressure+.42*local+2.7*dry)
    return p*mask
Wb=wear(Bzones,0,B)
Wd=wear(Dzones,1,D)
def thread(start,end,curv,amp):
    ax,ay=start;bx,by=end;dx=bx-ax;dy=by-ay;length=np.hypot(dx,dy)
    t=((X-ax)*dx+(Y-ay)*dy)/length**2
    away=(-(X-ax)*dy+(Y-ay)*dx)/length-curv*np.sin(np.pi*t)
    exposed=smooth(t/.18)*smooth((1-t)/.17)
    glint=pulse(away+.12,.47)*exposed
    underneath=pulse(away-.58,.54)*exposed
    hole=(pulse(X-ax,.76)*pulse(Y-ay,.68)+.82*pulse(X-bx,.72)*pulse(Y-by,.74))
    return amp*(.94*glint-.62*underneath-.80*hole)
# Positions traced in our working coordinates. Vary length and direction
# and do not continue a hidden passage through the skin or heel tie.
pb=[((1122,305.6),(1126.1,308.1),-.42,18),((1132.1,308.2),(1135.6,311.2),.47,20),
    ((1141.4,312.4),(1145.8,315.2),-.55,25),((1150.7,317.6),(1154.7,320.3),.40,19),
    ((1161.1,323.7),(1164.3,327.4),-.49,24),((1173.1,332.9),(1176.3,336.4),.59,21)]
pd=[((1271,266.7),(1272.5,271.0),.40,20),((1273.0,276.6),(1274.7,281.2),-.39,22),
    ((1274.5,286.1),(1273.9,290),.52,25),((1270.4,299.5),(1268.0,303.3),-.37,23),
    ((1264.8,306.2),(1261.9,310.5),.40,21),((1257.7,315.0),(1253.8,318.2),-.48,16)]
Tb=B*sum(thread(*r) for r in pb)
Td=D*sum(thread(*r) for r in pd)
def make(wb,wd,tb,td):
    paint=wb*Wb+wd*Wd+tb*Tb+td*Td
    out=np.uint8(np.clip(np.rint(rgb+paint[...,None]*np.array([1.028,1,.947])),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~((B>0)|(D>0)))
    assert not np.any(ch&((wall>0)|(A>0)|(C>0)))
    return Image.fromarray(out),ch
recipes={737:(1.1,0,0,0),738:(0,1.12,0,0),739:(0,0,1.1,1.1),740:(.95,.94,0,0),
         741:(.98,1.07,.79,.80),742:(1.24,1.15,.98,.92)}
V={}
for n,args in recipes.items():
    V[n]=make(*args);im,ch=V[n]; m=np.asarray(im)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (B,D)],
          [round(float(np.median(m[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,g['g']['A'],g['g']['B'],g['g']['D'])])

def scratch(x,y,xx,yy,amplitude,thick):
    dx=xx-x;dy=yy-y;sz=np.hypot(dx,dy)
    t=((X-x)*dx+(Y-y)*dy)/sz**2
    normal=((Y-y)*dx-(X-x)*dy)/sz
    normal-=.53*np.sin(np.pi*t)+.18*np.sin(t*8.6)
    grain=.67+.33*np.cos(t*10)
    taper=smooth(t/.17)*smooth((1-t)/.22)
    return amplitude*taper*grain*(pulse(normal+.18,thick)-.83*pulse(normal-.39,thick*1.1))
scrb=[(1111,299,1120,301,13,.44),(1119,303,1134,306,17,.47),(1133,300,1147,305,15,.53),
      (1134,306,1144,311,14,.36),(1147,309,1158,312,17,.47),(1150,313,1161,318,15,.45),
      (1158,316,1173,327,19,.49),(1167,325,1179,333,14,.47),(1174,328,1183,339,13,.47)]
scrd=[(1269,260,1274,274,17,.56),(1275,269,1279,282,13,.45),(1274,280,1278,289,16,.47),
      (1279,285,1282,300,17,.53),(1276,296,1273,308,19,.42),(1271,304,1265,316,16,.46),
      (1264,314,1254,321,15,.39),(1256,318,1244,326,12,.44)]
SV=B*sum(scratch(*r) for r in scrb)+D*sum(scratch(*r) for r in scrd)
for n,contrast in [(743,.73),(744,1.12)]:
    baseline=np.asarray(V[742][0],dtype=float)
    paint=contrast*SV
    arr=np.uint8(np.clip(np.rint(baseline+paint[...,None]*np.array([1.028,1,.947])),0,255))
    ch=np.any(arr!=rgb,axis=-1)
    assert not np.any(ch&~((B>0)|(D>0)))
    assert not np.any(ch&((wall>0)|(A>0)|(C>0)))
    V[n]=Image.fromarray(arr),ch
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (B,D)],
          [round(float(np.median(arr[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,g['g']['A'],g['g']['B'],g['g']['D'])])

best=int(sys.argv[9]) if len(sys.argv)>9 else 744
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_DESGASTE_Y_COSTURA_BD_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('736',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('B · Cruce / Crossing',(1091,282,1196,352)),('D · Talón / Heel',(1235,249,1294,339))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('736',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
