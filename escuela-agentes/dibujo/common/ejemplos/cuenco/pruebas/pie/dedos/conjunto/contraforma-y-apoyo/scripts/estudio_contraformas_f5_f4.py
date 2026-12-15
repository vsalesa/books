"""Draw the F5/F4 negative spaces and their common receiving plane.
The registered original is for diagnosis, labels and verification only.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter
base_path,control_path,source,out=map(Path,sys.argv[1:]); out.mkdir(parents=True,exist_ok=True)
base=Image.open(base_path).convert('RGB'); a=np.asarray(base,float)
earlier=Image.open(control_path).convert('RGB')
raw=np.asarray(Image.open(source).convert('RGB'))
y,x=np.indices((259,434),dtype=float)
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=Image.fromarray(np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],axis=-1))
X,Y=x+876,y+175; W=np.array([.213,.715,.072]); L=a@W
R=np.asarray(ref,float)@W
def S(z):
 z=np.clip(z,0,1);return z*z*(3-2*z)
def G(z,s):return np.exp(-.5*(z/s)**2)
def shape(pts,w=.54):
 m=Image.new('L',base.size);ImageDraw.Draw(m).polygon([(p-876,q-175) for p,q in pts],fill=255)
 return gaussian_filter(np.asarray(m,float)/255,w)
# Four independent anchor pairs. Outer toes in image order; F5 protrudes
# behind F4, and the lateral seam rises to the joined skin instead of
# running to the midfoot. The front rim beyond y390 is a no-paint guard.
S5=[(888,341),(893,333),(901,331),(907,332),(914,335),(925,338),(925,344),(915,350),(913,361),(906,366),(900,365),(894,360),(889,351)]
S4=[(906,359),(913,348),(922,340),(933,332),(947,327),(954,329),(949,339),(942,350),(939,359),(939,368),(935,376),(928,379),(922,378),(915,373),(910,368)]
# Old halo and near space traced from the 889 study; cover it once, using
# the plane receiving the toes rather than darkening the toe silhouette.
BED=[(883,344),(886,338),(892,345),(912,354),(929,364),(943,379),(939,387),(925,389),(908,383),(895,379),(884,370),(881,360)]
NAIL5=[(892,339),(897,335),(904,334),(911,336),(914,338),(909,341),(904,343),(898,343),(893,341)]
NAIL4=[(918,356),(923,352),(928,350),(934,352),(936,355),(932,360),(928,363),(921,361),(917,359)]
sf5=shape(S5); sf4=shape(S4); bed=shape(BED,1.05)
guard=(X>=879)&(X<=958)&(Y>=325)&(Y<=389)
rng=np.random.default_rng(894)
def noise(s):
 n=gaussian_filter(rng.normal(size=L.shape),s)
 return n/n.std()
fine=noise(.42); tooth=noise((.63,1.0)); group=noise((1.7,2.1))
hif=np.clip(L-gaussian_filter(L,.85),-9,9)
sepia=np.array([6.7,-1.34,-7.2])
def build(n,under,front,deposit,seating):
    # Preserve the source-study texture in transitional skin, and never
    # blend in the reference. Pure geometry and declared local ground values.
    F4=shape([(x+front*.34,y+front) if x<=942 and y>345 else (x,y) for x,y in S4],.65)
    F5=sf5*(1-.98*F4)
    floor=bed*(1-np.maximum(F5,F4))*guard
    floorLevel=166-14*G(X-893,9)*G(Y-365,13)+7*G(X-926,16)*G(Y-386,9)+2.4*tooth+1.5*group+.31*hif
    edge5=G(Y-(365+.22*(X-905)),2.65)*G(X-903,8.5)
    edge4=G(Y-(378+front+.18*(X-927)),2.5)*G(X-925,10.5)
    # contact is placed on the receiving plane, never all around the toe
    cast=-seating*np.maximum(25*edge5,29*edge4)
    paint=a+(floor*under)[...,None]*((floorLevel+cast)[...,None]+sepia-a)
    turns5=169+29*G(X-901,10.9)*G(Y-339,9.3)-26*G(Y-(362+.21*(X-901)),5.9)
    turns4=173+28*G(X-931,13.2)*G(Y-349,11.0)-29*G(Y-(373+front+.18*(X-925)),5.7)
    # One plate per toe, with a bright face separated from its cuticle edge.
    n5=shape(NAIL5,.41);n4=shape([(x+front*.34,y+front) for x,y in NAIL4],.45)
    cut5=shape([(893,341),(901,342),(909,340),(908,343),(902,345),(897,344)],.59)
    cut4=shape([(918,359+front),(925,362+front),(932,359+front),(931,362+front),(926,365+front),(920,363+front)],.51)
    bends4=-9*G(Y-(344-.26*(X-929)),.82)*G(X-936,5.2)-5*G(Y-(347-.18*(X-930)),.83)*G(X-939,4.0)
    bends5=-8*G(Y-(344-.3*(X-909)),.81)*G(X-911,4.1)
    if n in (895,896):
        n5=shape([(902,345),(906,340),(913,339),(918,341),(918,344),(912,348),(906,348),(902,347)],.40)
        n4=shape([(923,363),(926,358),(931,357),(936,361),(935,366),(930,370),(924,368),(921,366)],.42)
        cut5=shape([(902,347),(909,348),(916,344),(915,347),(908,350),(903,349)],.48)
        cut4=shape([(922,367),(929,369),(936,365),(934,368),(929,372),(923,370)],.51)
        turns5-=6*G(X-897,5.4)*G(Y-352,9.5)
        turns4-=7*G(X-919,4.7)*G(Y-369,7.1)
    shadeJoin=-13*G(Y-(354-.42*(X-915)),1.6)*G(X-912,5.0)
    turns5+=n5*(20 if n in (895,896) else 14)-cut5*(15 if n in (895,896) else 12)+bends5+shadeJoin
    turns4+=n4*(22 if n in (895,896) else 15)-cut4*(16 if n in (895,896) else 12)+bends4
    # Simulate hard graphite: paper openings modulate dark deposition only.
    openings=np.maximum(0,(fine-.54))*3.8*S((192-turns4)/32)
    pigment=deposit*(1.9*tooth+1.0*group+1.1*fine+openings)+.35*hif
    for new,m in [(turns5,F5),(turns4,F4)]:
        feather=S((np.minimum(957-X,Y-325))/5)
        bound=m*guard*feather*.89
        if n==896:
            # Leave useful detail on the dorsum; only rebuild the terminal
            # plates and the lower-side face and contact within each mask.
            loc=np.maximum.reduce([n4,n5,cut4,cut5])
            bound*=.42+.58*np.maximum(loc,S((Y-350)/18.))*1.0
        paint+=bound[...,None]*((new+pigment)[...,None]+sepia-paint)
    v=np.uint8(np.rint(np.clip(paint,0,255))); d=np.any(v!=a,axis=-1)
    assert not np.any(d&~guard)
    aq=lambda f:[round(float(np.median((v@W)[mask])),2) for mask in f]
    rec=(floor>.45)&(Y>373)&(X<942)
    print(n,int(d.sum()),int((d&rec).sum()),*aq([(F5>.6),(F4>.6),rec]))
    return Image.fromarray(v),d
versions=[(n,*build(n,u,v,d,k)) for n,u,v,d,k in [(891,.94,0,.62,.62),(892,.96,1.0,.95,.81),(893,1.0,1.9,.92,1.00),(894,.96,.8,1.04,1.09),(895,.95,.6,.82,1.03),(896,.86,.55,.95,1.02)]]
assert len({im.tobytes() for _,im,_ in versions})==len(versions)
name,chosen,d=versions[-1];P='PIE_CONTRAFORMAS_F5_F4_'
chosen.save(out/(P+'ESTUDIO.png'),optimize=True)
red=np.asarray(base).copy();red[d]=[228,30,44];red=Image.fromarray(red)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def crop(im,b):return im.crop(tuple(z-(876 if j%2==0 else 175) for j,z in enumerate(b)))
def paste(panel,im,label,x,y,w,h,near=False):
 ImageDraw.Draw(panel).text((x+4,y),str(label),font=f,fill='#38291f')
 rt=min(w/im.width,h/im.height)
 pic=im.resize((round(im.width*rt),round(im.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.LANCZOS)
 panel.paste(pic,(x+4,y+22))
plate=Image.new('RGB',(960,1180),'#f4ede3')
for i,(k,im) in enumerate([('Original',ref),('889 · Control tonal',base),('890 · Referencia de ensayo',earlier)]+[(tag,z) for tag,z,_ in versions]+[(str(name)+' / Original · 50 %',Image.blend(chosen,ref,.5)),('Rojo / Red vs 889',red)]):
 xx,yy=i%3*320,i//3*295
 paste(plate,im,k,xx,yy,310,186)
 paste(plate,crop(im,(882,328,959,390)),'Dedos y apoyo / Toes and support',xx,yy+212,310,66,True)
plate.save(out/(P+'COTEJO.jpg'),quality=92,optimize=True)
panel=Image.new('RGB',(920,186),'#f4ede3')
for j,(tag,im) in enumerate([('Original',ref),('889',base),(str(name),chosen),('Rojo / Red vs 889',red)]):
 paste(panel,crop(im,(882,327,958,391)),tag,j*230,6,225,145,True)
panel.save(out/(P+'MICRORRECORTES.png'),optimize=True)
zone=(878,326,962,393)
diag=crop(ref,zone).resize((504,402),Image.Resampling.NEAREST);dd=ImageDraw.Draw(diag)
def poly(pts,color):
 z=[((x-zone[0])*6,(y-zone[1])*6) for x,y in pts]
 dd.line(z+[z[0]],fill=color,width=3)
 for u,v in z[::4]:dd.ellipse((u-3,v-3,u+3,v+3),outline=color,width=3)
for pts,c in [(S5,'#08616b'),(S4,'#962f40'),(BED,'#afa549')]:poly(pts,c)
diag.save(out/(P+'BOCETO.png'),optimize=True)
