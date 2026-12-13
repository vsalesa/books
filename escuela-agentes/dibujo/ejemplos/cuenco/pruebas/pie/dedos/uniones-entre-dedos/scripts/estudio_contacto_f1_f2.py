"""F1–F2: contact-only study at fixed geometry; diagnostic overlay only.
Usage: python estudio_contacto_f1_f2.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_DEDOS_CORRECCION_CAPA.png PIE_F1_VALORES_CAPA.png
Tone is painted from manually placed shapes, never sampled from the reference.
"""
import sys
from io import BytesIO
from zipfile import ZipFile
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy.ndimage import gaussian_filter

with ZipFile(sys.argv[2]) as z:
    master=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
base=master.copy()
patch=Image.open(sys.argv[3]).convert('RGBA')
base.paste(patch,(886,314),patch)
f1=Image.open(sys.argv[4]).convert("RGBA")
base.paste(f1,(894,339),f1)
a=np.asarray(base)
box=(914,344,940,380)
x0,y0,x1,y1=box
y,x=np.mgrid[y0:y1,x0:x1].astype(float)
def region(points):
    s=8
    im=Image.new('L',((x1-x0)*s,(y1-y0)*s))
    ImageDraw.Draw(im).polygon([((u-x0)*s,(v-y0)*s) for u,v in points],fill=255)
    return np.asarray(im.resize((x1-x0,y1-y0),Image.Resampling.BOX))/255
# Skin side of the F2 overlap; protect the nail, underside and F1 layer.
skin=region([(927,344),(931,348),(928,354),(923,360),(924,367),(929,373),
             (928,377),(924,378),(919,371),(917,365),(918,359),(922,352)])
nail=region([(922,359),(929,356),(937,358),(939,367),(932,372),(922,367)])
mask=skin*(1-nail)
mask*=region([(925,346),(935,346),(935,377),(927,378),(920,372),
             (918,367),(918,364),(920,358),(922,353)])
# Candidate contact wedge, based on the visible junction, not a tracing of the source.
wedge=region([(926,351),(926,355),(924,360),(922,365),(925,372),(923,375),
              (920,370),(918,365),(920,360),(923,353)])
channels=np.array([1.0,1.02,1.02])
def painted(d, taper):
    v=np.clip(np.rint(a[y0:y1,x0:x1]+(mask*d*taper)[:,:,None]*channels),0,255).astype('uint8')
    dest=a.copy()
    dest[y0:y1,x0:x1]=v
    return Image.fromarray(dest)
mass=painted(-21*wedge,1)
seam=np.interp(y,[348,355,361,365,370,376],[928,924,921,919,922,927])
side=x-seam
along=np.exp(-.5*((y-365.)/5.3)**2)
across=np.exp(-.5*((side-1.0)/2.0)**2)
# The long test strengthens the pre-existing outline; keep it only as evidence.
long_contact=painted(-24*along*across,1)
# The actual dark accent is shorter and lives where the two visible forms meet.
# Restrict it to the inner F1 side, without filling the open F2 nail boundary.
mask=region([(918,355),(919,360),(917,365),(914,365),(912,362),(915,358)])
along=np.exp(-.5*((y-361.0)/2.8)**2)
across=np.exp(-.5*((x-(917.0-.17*(y-360)))/1.8)**2)
final=painted(-23*along*across,1)
b=np.asarray(final)
yhi,xhi=np.where(np.any(a!=b,axis=2))
assert len(xhi)>25 and xhi.min()>=x0 and xhi.max()<x1 and yhi.min()>=y0 and yhi.max()<y1
assert np.array_equal(a[y0:y1,x0:x1][mask==0],b[y0:y1,x0:x1][mask==0])
rgba=np.dstack((b[y0:y1,x0:x1],255*np.any(a[y0:y1,x0:x1]!=b[y0:y1,x0:x1],axis=2))).astype('uint8')
layer=Image.fromarray(rgba,'RGBA')
layer.save('PIE_F1_F2_CONTACTO_CAPA.png')
test=base.copy();test.paste(layer,(x0,y0),layer)
assert np.array_equal(np.asarray(test),b)
ref=Image.open(sys.argv[1]).convert('RGB')
# Original -> comparison only. Uniform registration as in local proportional study.
sx,sy=ref.width/base.width,ref.height/base.height
c0,c1=complex(879,383),complex(1290,330)
r0,r1=complex(882*sx,387*sy),complex(1277*sx,344*sy)
z=(r1-r0)/(c1-c0);off=r0-z*c0
# Local display-only nudge by two ends of the bright nail edge; anatomy is not warped.
off+=z*complex(3,-4)
ref=ref.transform(base.size,Image.Transform.AFFINE,(z.real,-z.imag,off.real,z.imag,z.real,off.imag),
                  resample=Image.Resampling.BICUBIC)
crop=(890,330,943,382)
thumb=(265,260)
zoom=lambda im: im.crop(crop).resize(thumb,Image.Resampling.LANCZOS)
tiles=[('1 ORIGINAL',zoom(ref)),('2 COPIA ANTERIOR',zoom(base)),('3 PRUEBA DE CONTACTO LARGO',zoom(long_contact)),
       ('4 ACENTO DE CONTACTO CORTO',zoom(final)),('5 ORIGINAL AL 50 % SOBRE 4',Image.blend(zoom(final),zoom(ref),.5))]
p=Image.new('RGB',(1375,544),'#f2eade');d=ImageDraw.Draw(p)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(txt,im) in enumerate(tiles):
    left=8+i*274;d.text((left,8),txt,font=font,fill='#38291f');p.paste(im,(left,32))
for i,(txt,im) in enumerate((('ANTES · CONJUNTO',base),('DESPUÉS · CONJUNTO',final))):
    left=8+i*680;d.text((left,299),txt,font=font,fill='#38291f');p.paste(im.resize((455,223),Image.Resampling.LANCZOS),(left,320))
p.save('PIE_F1_F2_CONTACTO_COTEJO.jpg',quality=90,optimize=True)
yd,xd=np.where(np.any(a!=b,axis=2))
print(f'Tonal layer: {len(xd)} pixels, bounds {xd.min()}..{xd.max()}, {yd.min()}..{yd.max()}; reconstruction exact')
