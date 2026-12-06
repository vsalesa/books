#!/usr/bin/env python3
"""Independent roughness study on the front stone of our layered drawing."""
import argparse
from io import BytesIO
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont

BOX=(869,437,1080,558)
def surface(layer):
    a=np.asarray(layer).copy()
    x0,y0,x1,y1=BOX
    b=a[y0:y1,x0:x1,:].copy()
    h,w=b.shape[:2]
    yy,xx=np.ogrid[:h,:w]
    alpha=b[:,:,3]
    assert (alpha>180).any()
    # We retain the form and ground contact. Interior roughness varies by plane.
    seeds=[(46,45,20,14),(78,29,25,15),(108,39,22,18),(132,28,18,16),(151,64,28,22),(92,77,30,18),(66,61,25,22)]
    rng=np.random.default_rng(11603)
    facets=Image.new("L",(w,h),128)
    pen=ImageDraw.Draw(facets)
    for i,(cx,cy,dx,dy) in enumerate(seeds):
        points=[(cx-dx*.81,cy-dy*.31),(cx-dx*.53,cy-dy*.78),(cx+dx*.44,cy-dy),
                (cx+dx,cy-dy*.24),(cx+dx*.66,cy+dy*.56),(cx-dx*.32,cy+dy*.77)]
        pen.polygon(points, fill=128+[7,-9,12,-8,8,7,-10][i])
    # Small irregular mineral flakes; the shorter right/down edge catches shadow.
    f2=Image.new("L",(w,h),128)
    p=ImageDraw.Draw(f2)
    for i in range(250):
        cx,cy,sx,sy=seeds[int(rng.integers(len(seeds)))]
        x,y=cx+rng.normal(0,sx*.63),cy+rng.normal(0,sy*.71)
        r=float(rng.uniform(1.0,5.5) if i%7 else rng.uniform(5.1,10.3))
        if not (4<x<w-4 and 4<y<h-4 and alpha[int(y),int(x)]>215):continue
        tilt=float(rng.uniform(-.7,.7))
        q=[(x-r*.61,y+r*tilt),(x-.1*r,y-.58*r),(x+.58*r,y-.35*r),(x+.83*r,y+.13*r),(x+.23*r,y+.43*r)]
        p.polygon(q,fill=int(128+rng.choice([-1,1])*rng.uniform(8,21)))
        p.line([q[-2],q[-1]],fill=int(128-rng.uniform(5,16)),width=1)
    f=np.asarray(facets.filter(ImageFilter.GaussianBlur(2.0)),dtype=float)-128.
    g=np.asarray(f2.filter(ImageFilter.GaussianBlur(.35)),dtype=float)-128.
    # Grain is spatially modulated; kept quiet near the bright crest and bottom contact.
    patches=np.exp(-((xx-58)/35)**2-((yy-55)/29)**2)+.78*np.exp(-((xx-142)/33)**2-((yy-65)/24)**2)
    noise=rng.normal(0,1.8,(h,w))*(.55+patches*.88)
    coarse=np.asarray(Image.fromarray(rng.integers(90,166,(23,39),dtype=np.uint8)).resize((w,h),Image.Resampling.BICUBIC),dtype=float)-128
    painted=[]
    for effect in (f,f+g+noise+coarse*(.08+patches*.14)):
        out=a.copy()
        q=b.copy()
        effect=effect*np.clip((alpha.astype(float)-90)/130,0,1)
        q[:,:,:3]=np.uint8(np.clip(np.round(b[:,:,:3].astype(float)+effect[:,:,None]),0,255))
        out[y0:y1,x0:x1,:]=q
        assert np.array_equal(a[:,:,3],out[:,:,3])
        painted.append(Image.fromarray(out))
    return painted

def build(path):
    with ZipFile(path) as a:
        stack=list(ET.fromstring(a.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(a.read(el.get("src")))).convert("RGBA")) for el in reversed(stack)]
    base=next(im for name,im in layers if name=="Piedras")
    variants=[base]+surface(base)
    pictures=[]
    for v in variants:
        p=Image.new("RGBA",base.size)
        for name,im in layers:
            p.alpha_composite(v if name=="Piedras" else im)
        pictures.append(p)
    before=np.asarray(pictures[0])
    after=np.asarray(pictures[-1])
    y,x=np.where(np.any(before!=after,axis=2))
    assert x.size and BOX[0]<=x.min()<=x.max()<BOX[2] and BOX[1]<=y.min()<=y.max()<BOX[3]
    print(f"{x.size} changed pixels; limits {x.min()} {y.min()} {x.max()} {y.max()}; cast shadows unchanged")
    return pictures,variants[-1]

def compare(ref,images):
    o=Image.new("RGB",(1510,580),"#f3efe6")
    d=ImageDraw.Draw(o)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((24,16),"Piedra delantera · el grano encima de la forma",font=ff(31),fill="#322a22")
    for x,label,img,box in zip((24,397,770,1143),("Original","Antes","Planos solamente","Planos + grano"),[ref]+images,
             [(1180,608,1515,803)]+[(852,421,1095,577)]*3):
        d.text((x,92),label,font=ff(20),fill="#3e342a")
        c=img.crop(box).convert("RGB")
        c=c.resize((342,round(342*c.height/c.width)),Image.Resampling.LANCZOS)
        o.paste(c,(x,125))
    d.text((24,389),"El grano no se reparte por igual: las marcas se agrupan y dejan respirar los planos.",font=ff(17),fill="#51463b")
    d.text((24,426),"Sin cambios de contorno ni de sombra proyectada. La gravilla y el apoyo en la manta se revisan aparte.",font=ff(17),fill="#51463b")
    return o

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("montage",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    pictures,stone=build(a.montage)
    stone.save(a.out/"PIEDRAS_RUGOSIDAD_CAPA_1320x646.png",optimize=True)
    if a.reference:
        with Image.open(a.reference) as im: compare(im,pictures).save(a.out/"PIEDRA_GRANO_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
