"""Construction study: fixed silhouette, separate tonal stages, diagnostic overlay only.
Usage: python estudio_valores_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_DEDOS_CORRECCION_CAPA.png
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
a=np.asarray(base)
box=(894,339,926,370)
x0,y0,x1,y1=box
y,x=np.mgrid[y0:y1,x0:x1].astype(float)
def region(points):
    s=8
    im=Image.new('L',((x1-x0)*s,(y1-y0)*s))
    ImageDraw.Draw(im).polygon([((u-x0)*s,(v-y0)*s) for u,v in points],fill=255)
    return np.asarray(im.resize((x1-x0,y1-y0),Image.Resampling.BOX))/255
# Manually observed inner skin window: it excludes the nail, neighboring toe and sole.
skin=region([(904,342),(909,343),(915,345),(920,349),(920,354),(917,360),
             (915,365),(911,364),(906,361),(903,358),(901,353),(901,348)])
nail=region([(903,340),(910,340),(915,342),(920,345),(923,351),
             (921,352),(915,348),(909,346),(904,345)])
mask=skin*(1-nail)
crest=region([(903,344),(914,345),(918,350),(910,355),(904,355),(901,351)])
flank=region([(917,347),(923,352),(919,365),(910,366),(903,360),
              (901,355),(908,355),(912,352)])
junction=region([(920,353),(921,358),(915,367),(908,365),(911,362),(915,360),(917,356)])
channels=np.array([1.0,1.02,1.02])
def painted(d, taper):
    v=np.clip(np.rint(a[y0:y1,x0:x1]+(mask*d*taper)[:,:,None]*channels),0,255).astype('uint8')
    dest=a.copy()
    dest[y0:y1,x0:x1]=v
    return Image.fromarray(dest)
mass=painted(5*crest-18*flank-16*junction,1)
# First softening still left an artificial pale rim. Replace its closed
# dark patch with a falloff across the rounded face and a small contact accent.
def smooth(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
face=smooth((y-346+.26*(x-908))/16)
contact=np.exp(-.5*((x-914.)/2.5)**2-.5*((y-361.)/3.2)**2)
rim=np.clip(gaussian_filter(skin,.7)*1.48,0,1)
final=painted(5*gaussian_filter(crest,1.6)-14*face-5*contact,rim)
b=np.asarray(final)
yhi,xhi=np.where(np.any(a!=b,axis=2))
assert len(xhi)>100 and xhi.min()>=x0 and xhi.max()<x1 and yhi.min()>=y0 and yhi.max()<y1
assert np.array_equal(a[y0:y1,x0:x1][mask==0],b[y0:y1,x0:x1][mask==0])
rgba=np.dstack((b[y0:y1,x0:x1],255*np.any(a[y0:y1,x0:x1]!=b[y0:y1,x0:x1],axis=2))).astype('uint8')
layer=Image.fromarray(rgba,'RGBA')
layer.save('PIE_F1_VALORES_CAPA.png')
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
tiles=[('1 ORIGINAL',zoom(ref)),('2 COPIA ANTERIOR',zoom(base)),('3 MASAS: LUZ Y SOMBRA',zoom(mass)),
       ('4 GRADIENTE APLICADO',zoom(final)),('5 ORIGINAL AL 50 % SOBRE 4',Image.blend(zoom(final),zoom(ref),.5))]
p=Image.new('RGB',(1375,544),'#f2eade');d=ImageDraw.Draw(p)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(txt,im) in enumerate(tiles):
    left=8+i*274;d.text((left,8),txt,font=font,fill='#38291f');p.paste(im,(left,32))
for i,(txt,im) in enumerate((('ANTES · CONJUNTO',base),('DESPUÉS · CONJUNTO',final))):
    left=8+i*680;d.text((left,299),txt,font=font,fill='#38291f');p.paste(im.resize((455,223),Image.Resampling.LANCZOS),(left,320))
p.save('PIE_F1_VALORES_COTEJO.jpg',quality=90,optimize=True)
yd,xd=np.where(np.any(a!=b,axis=2))
print(f'Tonal layer: {len(xd)} pixels, bounds {xd.min()}..{xd.max()}, {yd.min()}..{yd.max()}; reconstruction exact')
