"""Outer toes with receiving plane; calibrated local tone, no source pixel transfer.
Coordinates in the registered diagnostic grid (offset x=876,y=175).
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator
base_path,source,out=map(Path,sys.argv[1:4])
base=Image.open(base_path).convert('RGB'); a=np.asarray(base,float)
raw=np.asarray(Image.open(source).convert('RGB'))
y,x=np.indices((259,434),dtype=float)
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],axis=-1)
X,Y=x+876,y+175; W=np.array([.213,.715,.072]); L=a@W; refL=ref@W
out.mkdir(exist_ok=True,parents=True)
# Hand-selected homologous centers, not pixel correspondences across a shift.
# Pairs (current x/y/width/height, reference x/y/width/height).
SAMPLES={
 'A':((1056,276,13,10),(1050,272,13,10)),
 'B':((1149,307,12,9),(1149,303,12,9)),
 'D':((1273,285,8,11),(1279,282,7,10)),
 'tobillo':((1186,239,15,12),(1186,239,15,12)),
 'dedos':((932,357,12,9),(936,362,12,9)),
 'plantilla':((963,395,14,5),(963,398,14,5)),
 'cana':((967,412,16,6),(967,413,16,6)),
}
def core(rect):
 x,y,w,h=rect
 return (np.abs(X-x)<=w*.5)&(np.abs(Y-y)<=h*.5)
def ask(img,rect):
 q=img[core(rect)]; return np.round(np.quantile(q@W,[.15,.5,.85]),1),round(float(np.median(q[:,0]-q[:,2])),1)
for n,(b,r) in SAMPLES.items():print(n,ask(a,b),ask(ref,r))
if len(sys.argv)>4 and sys.argv[4]=='--measure':
 for i,im in enumerate([Image.fromarray(np.uint8(ref)),base]):
   im=im.resize((868,518));d=ImageDraw.Draw(im)
   for xx in range(890,1310,10):d.text(((xx-876)*2+1,2),str(xx),fill='red');d.line([((xx-876)*2,15),((xx-876)*2,518)],fill='#aa8380',width=1)
   for yy in range(180,432,10):d.text((0,(yy-175)*2),str(yy),fill='red');d.line([(24,(yy-175)*2),(868,(yy-175)*2)],fill='#aa8380',width=1)
   im.save(out/f'grid{i}.png')
 raise SystemExit
def S(z):
 z=np.clip(z,0,1);return z*z*(3-2*z)
def G(z,s):return np.exp(-.5*(z/s)**2)
def shape(pts,w=.60):
 m=Image.new('L',base.size);ImageDraw.Draw(m).polygon([(p-876,q-175) for p,q in pts],fill=255)
 return gaussian_filter(np.asarray(m,float)/255,w)
rng=np.random.default_rng(888)
noise=lambda v: gaussian_filter(rng.normal(size=L.shape),v)
fine=noise(.42);fine=fine/fine.std()
soft=noise((.9,1.42));soft=soft/soft.std()
chroma=np.array([6.2,-1.30,-6.8])
# F5 projects high behind F4. The F4 lower end partly occludes F5;
# their floor is one plane, but their small contact shadows are not parallel.
M5=shape([(886,341),(892,332),(903,331),(913,336),(925,339),(927,346),(920,351),(916,360),(911,369),(903,370),(895,363),(889,354)],.67)
M4=shape([(910,355),(919,340),(927,332),(941,326),(953,327),(957,334),(950,341),(944,354),(941,364),(936,375),(928,380),(920,381),(914,378),(909,371)],.71)
M5*=1-.88*M4
foot=shape([(882,344),(894,372),(909,383),(928,392),(952,393),(947,380),(930,372),(917,361),(898,348)],1.2)
floor=foot*(1-np.maximum(M5,M4))
guards=(X>=879)&(X<=960)&(Y>=325)&(Y<=394)
patch0=shape([(1024,268),(1045,260),(1062,272),(1076,297),(1094,334),(1091,352),(1072,361),(1059,344),(1054,321),(1047,293)],1.1)
patch1=shape([(1092,277),(1115,282),(1150,294),(1172,311),(1194,335),(1187,346),(1172,337),(1141,320),(1112,309),(1097,305)],1.1)
patch2=shape([(1268,257),(1275,269),(1286,287),(1289,306),(1282,318),(1272,327),(1255,332),(1263,322),(1271,315),(1276,300),(1272,279)],1.1)
# Avoid a single luminance gate across different materials. For cane only,
# the narrow strip between y404 and y419 avoids the bright turning lip.
patchC=shape([(902,403),(928,408),(952,410),(978,409),(1004,405),(1027,398),(1046,392),(1071,386),(1069,392),(1041,404),(1019,413),(986,421),(954,424),(922,420),(904,414)],1.3)
toneDomain=np.maximum.reduce([patch0,patch1,patch2,patchC])>0
f5lights=G(X-901,12)*G(Y-339,7)
f4lights=G(X-932,13)*G(Y-353,9)
nail5=shape([(892,339),(896,335),(903,334),(911,337),(911,340),(908,343),(901,344),(895,342)],.47)
nail4=shape([(918,357),(922,352),(928,351),(934,354),(934,358),(930,364),(923,363),(918,360)],.53)
b5=shape([(893,341),(902,342),(909,342),(908,344),(900,345),(894,343)],.56)
b4=shape([(918,359),(925,363),(930,362),(930,364),(925,366),(919,363)],.6)
# Local nail planes and falange creases fade back into skin instead of closed outlines.
H5=166+32*f5lights-17*G(Y-(359+.35*(X-905)),5.4)
H4=172+29*f4lights-25*G(Y-(374+.12*(X-925)),5.0)
H5+=12*nail5-13*b5-9*G(Y-(347-.18*(X-914)),.77)*G(X-916,5.1)
H4+=17*nail4-12*b4-8*G(Y-(345-.20*(X-935)),.8)*G(X-935,4.0)
H4+=-7*G(Y-(349-.17*(X-937)),.72)*G(X-939,3.8)
# The hard graphite leaves paper gaps in the pigment; no generic white veil.
texture=1.6*soft+1.7*fine+4.0*np.maximum(fine-.65,0)
H5+=texture;H4+=texture
def build(number, toeStrength, valueStrength, contact):
    rgb=a.copy()
    # Restrict tonal adjustment to confirmed local washes. Moderate analytic
    # value shifts rather than transplanting the darker reference distributions.
    # Preserve bright fibers with a soft rolloff per material.
    tones=(19*patch0*(1-.45*S((L-177)/29))+11*patch1*(1-.44*S((L-173)/28))+
           20*patch2*(1-.62*S((L-158)/28))+16*patchC*(1-.90*S((L-155)/25)))*valueStrength
    rgb-=tones[...,None]*np.array([.99,1.,1.02])
    short5=G(Y-(368+.41*(X-906)),2.35)*G(X-906,8.0)
    short4=G(Y-(379+.11*(X-926)),2.40)*G(X-925,9.0)
    throw=-np.maximum(23*short5,24*short4)*floor*guards*contact
    # Fill just the two exterior casquettes using separate anatomical planes,
    # leaving F3 and the footbed's front edge as controls.
    for field,gate in ((H5,M5),(H4,M4)):
        mask=gate*guards*toeStrength
        rgb+=mask[...,None]*(field[...,None]+chroma-rgb)
    if number==890:
        # Keep the existing study's nail cuts legible, draw only the folding
        # plane down to the shared contact. Preserve the baseline grain and
        # test a localized turning shadow, not another all-over casquette.
        hair=np.clip(L-gaussian_filter(L,.85),-8,8)
        fold1=G(X-901,8.5)*G(Y-(355+.42*(X-902)),3.6)*M5
        fold2=G(X-920,11.)*G(Y-(370+.24*(X-920)),3.4)*M4
        pigment=(1-.36*np.maximum(fine-.15,0).clip(0,1))
        toeShift=(-13*fold1-19*fold2-4.1*M4)*pigment+1.25*hair*(M5+M4)
        rgb+=toeShift[...,None]*guards[...,None]
    rgb+=throw[...,None]
    im=np.uint8(np.rint(np.clip(rgb,0,255))); d=np.any(im!=a,axis=-1)
    assert not np.any(d&~(toneDomain|guards))
    print(number,int(d.sum()),int((d&guards).sum()),int((d&toneDomain).sum()),
          {k:ask(im,b) for k,(b,r) in SAMPLES.items()})
    return Image.fromarray(im),d
versions=[(n,*build(n,t,v,c)) for n,t,v,c in [(885,.72,0.,.78),(886,.76,.58,.84),(887,.88,.90,1.0),(888,.92,1.0,1.15),(889,0,1.0,0),(890,0,1.0,1.12)]]
name,chosen,d=versions[-1];assert len({im.tobytes() for _,im,_ in versions})==len(versions)
P='PIE_DEDOS_EXTERIORES_Y_VALOR_'
chosen.save(out/(P+'ESTUDIO.png'),optimize=True)
next(im for n,im,_ in versions if n==889).save(out/(P+"CONTROL_VALOR.png"),optimize=True)
red=np.asarray(base).copy();red[d]=[228,30,44]; red=Image.fromarray(red)
ori=Image.fromarray(np.uint8(ref))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def crop(im,b):return im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(b)))
def paste(panel,im,label,x,y,w,h,near=False):
 ImageDraw.Draw(panel).text((x+4,y),str(label),font=f,fill='#38291f')
 rt=min(w/im.width,h/im.height)
 pic=im.resize((round(im.width*rt),round(im.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.LANCZOS)
 panel.paste(pic,(x+4,y+22))
plate=Image.new('RGB',(960,1180),'#f4ede3')
for i,(k,im) in enumerate([('Original',ori),('884',base)]+[(tag,z) for tag,z,_ in versions]+[(str(name)+' / Original · 50 %',Image.blend(chosen,ori,.5)),('Rojo / Red vs 884',red)]):
 xx,yy=i%3*320,i//3*295
 paste(plate,im,k,xx,yy,310,186)
 paste(plate,crop(im,(887,329,959,399)),'Dos dedos / Two toes',xx,yy+212,310,67,True)
plate.save(out/(P+'COTEJO.jpg'),quality=92,optimize=True)
panel=Image.new('RGB',(1040,375),'#f4ede3')
for i,(k,b) in enumerate([('F5/F4 y apoyo / Toes and support',(887,330,956,394)),('Cuero A y B / Leather A and B',(1040,267,1191,356))]):
 ImageDraw.Draw(panel).text((4,i*184+3),k,font=f,fill='#38291f')
 for j,(tag,im) in enumerate([('Original',ori),('884',base),(str(name),chosen),('Rojo / Red vs 884',red)]):
  paste(panel,crop(im,b),tag,j*260,i*184+25,250,124,True)
panel.save(out/(P+'MICRORRECORTES.png'),optimize=True)
