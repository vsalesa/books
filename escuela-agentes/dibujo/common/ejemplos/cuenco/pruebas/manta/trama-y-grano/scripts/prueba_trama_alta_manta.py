"""M1c: compare fixed and fold-following woven thread, with no reference pixel transfer."""
from argparse import ArgumentParser
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf
p=ArgumentParser()
p.add_argument('ora'); p.add_argument('reference'); p.add_argument('output')
args=p.parse_args()
with ZipFile(args.ora) as z:
    base=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
    layers={l.attrib['name']:np.asarray(Image.open(BytesIO(z.read(l.attrib['src']))).convert('RGBA'),dtype=np.float32)[:,:,3]/255
            for l in ET.fromstring(z.read('stack.xml')).iter('layer')
            if l.attrib['name'] in ('Cuenco','Manta','Tramo visible del cordel','Tramo posterior del cordel','Pie y sandalia','Piedras')}
w,h=base.size
assert (w,h)==(1320,646)
Y,X=np.indices((h,w),dtype=np.float32)
protect=np.prod([1-layers[name] for name in ('Cuenco','Tramo visible del cordel','Tramo posterior del cordel','Pie y sandalia','Piedras')],axis=0)
def sm(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
gate=(sm((X-680)/44)*sm((1064-X)/62)*sm((Y-115)/24)*sm((347-Y)/50)*
      sm((layers['Manta']-.30)/.67)*sm((protect-.60)/.39))
xx=X-792; yy=Y-180
rgb=np.asarray(base,dtype=np.float32)
rng=np.random.default_rng(108)
z=rng.standard_normal(yy.shape).astype(np.float32)
def grain(sig):
    n=gf(z,sig); return n/n.std()
flow,breaks,variation,fuzz=[grain(s) for s in (9,3.8,20,.65)]
def texture(bend):
    # The crest tips the warp and compresses the weft down the right slope.
    # This map is drawn by hand from the depicted fold; it is not sampled from the original.
    half=sm((X-771)/122)
    crest=146+.0025*(X-812)**2
    distance=(Y-crest)
    u=xx+.33*yy+.47*flow
    v=yy-.33*xx+.49*flow
    if bend:
        u=u+(8+13*half)*np.tanh((distance-36)/27)-.0018*xx**2
        v=v-14*np.tanh((X-814)/72)+8*np.tanh((distance-30)/22)+.08*half*distance
    a,b=u/4.0,v/5.15
    ai,bi=np.floor(a).astype('int32'),np.floor(b).astype('int32')
    af,bf=a-ai,b-bi
    sel=(ai+bi)%2==0
    warp=np.exp(-((af-.48)/.239)**2)
    weft=np.exp(-((bf-.52)/.199)**2)
    wa=warp*(.60+.40*sel)*(1-.49*weft*~sel)
    wb=weft*(.60+.40*~sel)*(1-.49*warp*sel)
    # Pairs of light/occlusion move across the raised yarn, instead of stamping dark lines.
    sh=(np.exp(-((af-.73)/.18)**2)*(.54+.46*sel)
       +np.exp(-((bf-.73)/.17)**2)*(.54+.46*~sel))
    thread=5.1*(wa+wb)-5.9*sh
    thread-=gf(thread,5)
    gaps=.32+.68*sm((breaks+1.6)/2.4)
    lit=.50+.50*sm((gf(rgb.mean(axis=2),4)-145)/46)
    old=rgb.mean(axis=2)
    old-=gf(old,1.15)
    return gate*(2.35*thread*gaps*lit*(1+.30*np.clip(variation,-1,1))+.73*fuzz-.47*old)
def paint(value):
    out=np.round(np.clip(rgb+value[:,:,None]*np.array([.99,1.,1.02]),0,255)).astype('uint8')
    changed=np.any(out!=rgb,axis=2)
    assert not np.any(changed & ((X<680)|(X>1064)|(Y<115)|(Y>347)|(protect<.60)|(layers['Manta']<.30)))
    print('cambios',changed.sum(),'sesgo tonal',float((out-rgb)[changed].mean()))
    return Image.fromarray(out)
a,b=paint(texture(False)),paint(texture(True))
ref=Image.open(args.reference).convert('RGB').resize(base.size,Image.Resampling.LANCZOS)
lab=['Original','Antes','A · tejido fijo','B · tejido que gira con la cara']
canvas=Image.new('RGB',(1260,465),'#f2ede4'); d=ImageDraw.Draw(canvas)
for i,(im,label) in enumerate(zip((ref,base,a,b),lab)):
    u=12+i*313
    d.text((u,10),label,fill='#26201a')
    canvas.paste(im.resize((300,147),Image.Resampling.LANCZOS),(u,31))
    canvas.paste(im.crop((731,132,1031,327)),(u,203))
    canvas.paste(im.crop((800,168,951,191)).resize((300,46),Image.Resampling.LANCZOS),(u,408))
d.text((12,186),'Zona alta · misma escala',fill='#26201a')
canvas.save(args.output,quality=92,optimize=True)
