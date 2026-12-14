"""631 study: broken leather sheen vs anchored crossing stitches."""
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
rng=np.random.default_rng(632)
def anis(x,y,l,w,angle,curve=0):
    theta=math.radians(angle)
    dx,dy=X-x,Y-y
    t=dx*math.cos(theta)+dy*math.sin(theta)
    n=-dx*math.sin(theta)+dy*math.cos(theta)-curve*t*t
    return np.exp(-.5*(t/l)**4-.5*(n/w)**2)
def abrasion(mask,centers):
    out=np.zeros_like(Y)
    for x,y,n,l,angle in centers:
        for i in range(n):
            xx=x+rng.uniform(-l,l); yy=y+rng.uniform(-l*.62,l*.62)
            w=rng.uniform(.35,.8); ang=angle+rng.uniform(-62,58)
            ln=rng.uniform(1,3.8); hh=rng.uniform(9,24)
            out+=hh*(anis(xx,yy,ln,w,ang,.018)-.66*anis(xx+.5,yy+1.25,ln*.95,w*1.35,ang,.018))
    return np.clip(out,-21,28)*mask
A=abrasion(a,[(953,308,7,9,-20),(981,295,13,12,-43),(1012,282,15,12,-40),(1034,277,19,12,-27),(1063,293,18,8,55),(1072,311,15,9,65),(1081,332,18,7,58),(1088,352,20,8,63),(1086,371,17,9,50)])
B=abrasion(b,[(1106,295,12,10,26),(1128,300,13,10,26),(1147,309,9,10,29),(1165,323,9,8,40),(1178,334,6,6,45)])
D=abrasion(d,[(1275,260,8,7,72),(1278,278,10,8,71),(1270,301,12,8,124),(1255,318,11,8,145)])
C=abrasion(c,[(1141,186,8,10,19),(1171,194,10,10,16),(1193,201,10,12,18),(1213,205,10,9,12)])
def curve(path):
    points=np.array(path,dtype=float)
    lens=np.r_[0,np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=1))]
    return points,lens
def anchored(mask,path,step):
    pts,l=curve(path); z=0.9*step
    out=np.zeros_like(Y); j=0
    while z<l[-1]-2:
        x,y=[np.interp(z,l,pts[:,i]) for i in (0,1)]
        x1,y1=[np.interp(z+1,l,pts[:,i]) for i in (0,1)]
        x0,y0=[np.interp(z-1,l,pts[:,i]) for i in (0,1)]
        angle=math.degrees(math.atan2(y1-y0,x1-x0)); th=math.radians(angle)
        normal=np.array([-math.sin(th),math.cos(th)])
        if j%6!=4:
            ln=rng.uniform(1.05,2.1); thick=rng.uniform(.31,.53); amp=rng.uniform(17,34)
            stitch=anis(x,y,ln,thick,angle+35,.08)
            cross=anis(x+.15,y-.1,ln*.8,thick*.92,angle-40,-.07)
            p0=np.array([x,y])-1.2*normal;p1=np.array([x,y])+1.2*normal
            holes=anis(*p0,.55,.49,angle)+anis(*p1,.55,.49,angle)
            cast=anis(x+.55,y+.72,ln,thick*1.4,angle+35,.08)
            out+=amp*(stitch+.68*cross*(1-.82*stitch)-.38*cast)-19*holes
        j+=1;z+=step*rng.uniform(.78,1.3)
    return out*mask
SA=anchored(a,[(1061,306),(1066,324),(1070,344),(1073,359),(1074,373)],6.6)+anchored(a,[(1082,303),(1090,327),(1097,347),(1101,362),(1099,369)],7.9)
SB=anchored(b,[(1095,291),(1115,291),(1139,301),(1162,314),(1178,331)],7.5)
SD=anchored(d,[(1273,253),(1275,272),(1271,290),(1260,306),(1247,319)],7.6)
# Broader worn planes are controlled separately from their broken lit lips.
def wearplane(mask, specs):
    out=np.zeros_like(Y)
    for x,y,ln,w,ang,amp in specs:
        out+=amp*(anis(x,y,ln,w,ang,.018)-.68*anis(x+1.6,y+2,ln*1.14,w*1.46,ang,.015))
    return np.clip(out,-28,32)*mask
wa=wearplane(a,[(961,304,10,1.8,-19,18),(985,293,9,2.1,-28,24),(1017,279,10,2.2,-26,20),(1040,270,5,1.2,-14,22),(1054,281,5,1.4,27,24),(1059,299,8,2.4,66,21),(1074,320,7,2.0,66,26),(1078,342,6,1.4,46,22),(1083,360,7,2.2,69,21),(1093,368,3,1.4,79,20)])
wb=wearplane(b,[(1106,295,4,1.3,25,20),(1120,298,8,1.4,14,24),(1135,306,6,1.3,49,21),(1152,314,7,1.4,31,20),(1168,326,6,1.3,37,18)])
wd=wearplane(d,[(1276,259,7,1.2,82,17),(1277,278,6,1.6,92,21),(1266,303,7,1.5,124,27),(1255,318,5,1.2,141,25)])
wc=wearplane(c,[(1154,188,8,1.4,16,18),(1173,194,5,1.8,24,17),(1196,201,7,1.4,21,19)])
# Permit the crossings only along the visible stitch courses, while depressed
# ends and a narrow cast shadow keep the thread tied to the leather surface.
seat=.58*(SA+SB+SD)
M=np.maximum.reduce((a,b,c,d))
V={}
recipes={
632:A+.86*B+.85*D+.7*C,
633:.64*(A+B+D+C)+SA+SB+SD,
634:.93*A+.9*B+.86*D+.72*C+.78*(SA+SB+SD),
635:wa+.71*A,
636:wb+wd+.61*(B+D),
637:.67*(wa+wb+wd+wc)+.56*(A+B+D+C),
638:.66*(wa+wb+wd+wc)+.65*(A+B+D+C)+1.2*SA,
639:.65*(wa+wb+wd+wc)+.64*(A+B+D+C)+1.18*(SB+SD),
640:.83*(wa+wb+wd)+.58*wc+.65*(A+B+D+C)+seat,
641:.88*wa+.85*wb+.79*wd+.47*wc+.85*A+.8*(B+D)+.64*C+.96*SA+.7*(SB+SD),
642:.72*wa+.58*wb+.85*wd+.59*wc+1.05*A+1.03*B+.92*D+.70*C+.75*SA+.95*(SB+SD),
}
for n,t in recipes.items():
    # Keep the median broad fill where it was and preserve the sole hierarchy.
    t=np.clip(t,-34,41)
    im=np.uint8(np.clip(np.rint(rgb.astype(float)+t[...,None]),0,255)); ch=np.any(im!=rgb,axis=-1)
    assert ch.any() and not np.any(ch&(M==0))
    print(n,int(ch.sum()),[round(float(np.mean(t[m>.7])),2) for m in (a,b,c,d)])
    V[n]=Image.fromarray(im),ch
best=642
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_CORREAS_DESGASTE_Y_CRUCES_'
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
