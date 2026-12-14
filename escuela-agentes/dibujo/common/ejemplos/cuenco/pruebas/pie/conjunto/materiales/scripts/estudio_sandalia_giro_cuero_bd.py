"""Trace uneven leather face widths and the B seat from the native original."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont

study,proof,masks,texture,edge,legacy,previous,native=map(Path,sys.argv[1:9])
original_argv=sys.argv
try:
    sys.argv=[str(previous),str(study),str(proof),str(masks),str(texture),str(edge),str(legacy),
              str(previous.with_name('estudio_sandalia_planos_y_trama.py'))]
    g={}
    src=previous.read_text()
    exec(compile(src[:src.index('\nbest=int')],str(previous),'exec'),g)
finally:
    sys.argv=original_argv
base=g['base']; ref0=g['ref']; rgb=np.asarray(base,dtype=float); lighting=np.asarray(g['V'][716][0],dtype=float)
X,Y,wall,v,z,x,fat,smooth,top,shelf,bmask,dmask=(g[k] for k in ('X','Y','wall','v','z','x','fat','smooth','top','shelf','b_mask','d_mask'))


# Affine registration fitted to the older diagnostic crop, measured in
# original-image coordinates. Never used to supply a pixel of the paint.
from scipy.ndimage import map_coordinates
src=Image.open(native).convert('RGB');assert src.size==(1820,864)
y,x=np.indices((259,434),dtype=float)
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=Image.fromarray(np.stack([map_coordinates(np.asarray(src)[...,k],xy,order=1) for k in range(3)],axis=-1))
assert np.corrcoef(np.asarray(ref).ravel(),np.asarray(ref0).ravel())[0,1]>.93

# A/B/C/D masks and floor remain fixed. Read the native reference first:
# B's broad face turns down where it meets the sole, with a tucked dark
# channel. On D, the brightest surface hugs the heel turn then disappears.
# Assign center lines and width keys for the broad face and side plane
# separately. The geometry is that of our study, not copied from the original.
B=bmask;D=dmask
L=rgb@np.array([.213,.715,.072])
from scipy.ndimage import gaussian_filter
def pulse(q,r):return np.exp(-.5*(q/r)**2)
def ramp(a,b,width):return smooth((X-a)/width)*smooth((b-X)/width)
def tr(a,b,w):return smooth((Y-a)/w)*smooth((b-Y)/w)
xb=[1106,1119,1132,1145,1156,1166,1174,1184]
Bmid=np.interp(X,xb,[300,300,303,307,314,321,329,339])
Breadth=np.interp(X,xb,[4.3,5.5,6.8,7.2,5.3,4.2,3.8,2.4])
Bside=np.interp(X,xb,[4.5,6.8,6.6,6.3,5.7,4.9,3.8,2.7])
Bseat=ramp(1153,1187,6)
k=(Y-Bmid)/Breadth
# Interior sections turn with the strap. Embed the dark folds only in the
# turning sections. The section near the sole narrows but remains attached.
shoulder=(17+8*pulse(X-1145,13)+5*pulse(X-1171,9))*pulse(k+.35,.64)
side=-(12+10*pulse(X-1158,17))*pulse((Y-Bmid-Bside)/Breadth,.47)
wedges=((7*pulse(X-1126,6)-10*pulse(X-1141,5)+13*pulse(X-1150,5))*
        pulse(k+.06-.13*np.sin(X*.13),.50))
heelkey=[251,262,271,281,294,303,312,319,326]
Dmid=np.interp(Y,heelkey,[1269,1272,1274,1276,1276,1272,1264,1255,1244])
Dface=np.interp(Y,heelkey,[1.15,2.1,2.9,4.2,3.8,4.5,3.0,2.5,1.8])
Dinside=np.interp(Y,heelkey,[2.8,3.8,4.8,5.7,5.3,5.2,4.7,3.6,2.4])
dk=(X-Dmid)/Dface
Dshoulder=(15+10*pulse(Y-302,13)+6*pulse(Y-268,8))*pulse(dk-.28,.78)
Dside=-(15+9*pulse(Y-292,13))*pulse((X-Dmid+Dinside)/Dface,.51)
Dvary=(10*pulse(Y-311,4.2)-9*pulse(Y-291,5)+11*pulse(Y-274,4.8))*pulse(dk-.3,.63)
# Preserve fine-scale variation already present, and replace only broad
# values on the painted faces. No extra thread and no uniform highlight line.
fine=L-gaussian_filter(L,1.45)
Brough=B*ramp(1104,1187,7)
Drough=D*tr(252,328,8)
Bwide=Brough*(shoulder+side+wedges+(Bseat*(-11*pulse(Y-Bmid-4,2.8)+5*pulse(Y-Bmid-1.6,1.5))))
Dwide=Drough*(Dshoulder+Dside+Dvary)
Bspot=(Y-(323+.98*(X-1167)))
shadow=-12*ramp(1169,1193,7)*pulse(Bspot-9,3.7)*shelf*(g['all_leather']==0)
def make(b,d,q,outside,rebuild):
    # Flatten the old broad ramp in this limited window, not the grain.
    old_plane=gaussian_filter(L,2.8)
    st=Brough*rebuild*np.clip(166-old_plane,-21,18)
    st+=Drough*rebuild*np.clip(159-old_plane,-16,16)
    paint=b*Bwide+d*Dwide+q*(Brough*wedges+Drough*Dvary)+outside*shadow+st
    out=np.uint8(np.clip(np.rint(rgb+paint[...,None]*np.array([1.028,1,.947])),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~((Brough>0)|(Drough>0)|(shadow!=0)))
    assert not np.any(ch&((wall>0)|(g['A']>0)|(g['C']>0)))
    return Image.fromarray(out),ch
recipes={729:(1.,0,0,0,0),730:(0,.94,0,0,0),731:(1.03,0,0,.98,0),732:(.94,.97,.45,.75,.45),
         733:(1.24,1.18,.54,1.1,.20),734:(1.06,1.14,.55,.88,.62)}
V={}
for n,args in recipes.items():
    V[n]=make(*args);im,ch=V[n]; m=np.asarray(im)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (Brough,Drough,shelf)],
          [round(float(np.median(m[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,g['A'],g['B'],g['D'])])

# Repaint the inner lip in two contrasted passages and deepen the final
# B attachment on the sole-facing side. Avoid a continuous bright extrusion.
for n,drive,reinforce in [(735,.86,.92),(736,1.12,1.28)]:
    rgb2=np.asarray(V[734][0],dtype=float)
    inner=dk+.54
    rear=(18*pulse(Y-276,6)+19*pulse(Y-308,8))*pulse(inner,.31)
    cut=13*pulse(Y-293,7)*pulse(inner,.55)
    heel_dim=(13*pulse(Y-278,15)+12*pulse(Y-310,9))*pulse(dk-.31,.74)
    back=Drough*(rear-cut-heel_dim)
    # The compressed end is set off by a short dark triangular return; the
    # tight ramp ends exactly at the B mask so the skin is not modified.
    fold=np.exp(-.5*((Y-Bmid-Bside+1.6)/(1.17+.075*np.maximum(0,1182-X)))**2)
    wedge=-24*Brough*ramp(1158,1185,8)*fold
    broken=5*Brough*(7*pulse(X-1153,3)+8*pulse(X-1172,4))*pulse(k+.22,.50)/5
    p=drive*(back+broken)+reinforce*(wedge+.39*shadow)
    arr=np.uint8(np.clip(np.rint(rgb2+p[...,None]*np.array([1.028,1,.947])),0,255))
    ch=np.any(arr!=rgb,axis=-1)
    assert not np.any(ch&~((Brough>0)|(Drough>0)|(shadow!=0)))
    assert not np.any(ch&((wall>0)|(g['A']>0)|(g['C']>0)))
    V[n]=Image.fromarray(arr),ch
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (Brough,Drough,shelf)],
          [round(float(np.median(arr[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,g['A'],g['B'],g['D'])])

best=int(sys.argv[9]) if len(sys.argv)>9 else 736
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_GIRO_CUERO_BD_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('690',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,420),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('B · Cruce / Crossing',(1091,282,1196,352)),('D · Talón / Heel',(1235,249,1294,339))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
