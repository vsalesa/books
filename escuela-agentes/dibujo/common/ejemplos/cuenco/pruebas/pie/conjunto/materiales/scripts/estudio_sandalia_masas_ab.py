"""A/B study: hand-traced asymmetric tonal masses, no copied pixels."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
p=Path(sys.argv[1])
argv=sys.argv
try:
    sys.argv=[str(p),*argv[2:]]
    src=p.read_text()
    g={}
    exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),g)
finally:
    sys.argv=argv
ref=g['ref']; base=g['base']; pre=g['V'][749][0]
rgb=np.array(pre,dtype=float)
A,B,C,D,wall=[g[k] for k in ('M','B','C','D','wall')]
def show(im,b):
    box=(b[0]-876,b[1]-175,b[2]-876,b[3]-175)
    return im.crop(box)
if '--inspect' in sys.argv:
    z=Image.new('RGB',(765,450),'white')
    for j,im in enumerate((ref,base,pre)):
        c=show(im,(1010,267,1180,389)).resize((255,183))
        z.paste(c,(255*j,10)); z.paste(im.resize((255,152)),(255*j,220))
    z.save('inspection.png')
    raise SystemExit
# Each boundary is drawn independently in absolute coordinates. Feathering
# is local to the brush values, never a blur of the painting.
def brush(points,softness,gate):
    m=Image.new('L',base.size)
    ImageDraw.Draw(m).polygon([(x-876,y-175) for x,y in points],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(softness)),float)*gate/255
matte=brush([(1056,307),(1062,303),(1070,305),(1080,313),(1084,326),(1081,334),(1084,339),(1077,345),(1068,341),(1064,333),(1058,330)],3,A)
shoulder=brush([(1077,282),(1090,285),(1097,300),(1094,307),(1087,304),(1076,299),(1071,292)],2.5,A)
wedge=brush([(1075,351),(1085,343),(1096,340),(1101,349),(1101,362),(1092,372),(1082,373),(1083,362)],2.8,A)
warm=brush([(1059,339),(1067,345),(1077,350),(1077,360),(1073,364),(1074,373),(1069,379),(1062,370),(1060,362)],3.4,A)
rim=brush([(1060,326),(1060,338),(1065,347),(1066,357),(1063,362),(1058,349),(1056,335)],1.6,A)
seat=brush([(1100,307),(1116,307),(1127,313),(1142,317),(1137,321),(1127,320),(1112,317),(1103,316)],2.0,B)
turn=brush([(1104,299),(1119,300),(1128,306),(1139,308),(1146,313),(1138,313),(1127,310),(1112,306),(1103,305)],2.9,B)
cases={
751:(1,0,0,0,0,0),752:(0,0,1.3,0,0,0),753:(0,0,0,0,0,1.2),
754:(1.25,1,1.1,1,1,0),755:(1.25,1,1.1,1,1,1.2),756:(1.62,1.25,1.45,1.3,.65,1.2)}
V={}
for n,(a,b,c,d,e,f) in cases.items():
    tonal=-22*a*matte+13*b*shoulder-26*c*wedge+6*d*warm+8*e*rim+f*(-24*seat+10*turn)
    out=np.uint8(np.clip(np.rint(rgb+tonal[...,None]*np.array([1.04,1,.92])),0,255))
    changed=np.any(out!=rgb,axis=-1)
    assert not np.any(changed&~((A>0)|(B>0)))
    assert not np.any(changed&((wall>0)|(C>0)|(D>0)))
    V[n]=Image.fromarray(out)
    print(n,changed.sum(),[int((changed&(q>0)).sum()) for q in (A,B)],
          [round(float(np.median(out[q>.7]@np.array([.213,.715,.072]))),1) for q in (g['shelf'],wall,g['A'],g['g']['B'],D)])
best=int(sys.argv[10]) if len(sys.argv)>10 else 755
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),pre,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_MASAS_AB_'
tiles=[('Original',ref),('690',base),('749',pre)]+[(str(k),v) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]
p=Image.new('RGB',(1260,((len(tiles)+2)//3)*270),bg)
for k,(tag,i) in enumerate(tiles):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,box) in enumerate([('A · Empeine / Instep',(1022,271,1110,385)),('B · Cruce / Crossing',(1091,282,1164,335))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    for k,(tag,i) in enumerate([('Original',ref),('749',pre),(str(best),im),('Rojo / Changes',red)]):
        add(m,show(i,box),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
