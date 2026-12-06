#!/usr/bin/env python3
"""Local cloth fold under the sole. Does not read the reference while drawing."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def make_fold(im):
    a=np.asarray(im).copy()
    h,w=a.shape[:2]
    yy,xx=np.ogrid[:h,:w]
    z=(xx-960)/145.
    u=(xx-892)/230.
    ridge=446-0.09*(xx-925)+13*np.exp(-((xx-1031)/51.)**2)-7*np.exp(-((xx-965)/36.)**2)
    lo=ridge+26+7*np.sin((xx-887)/54.)
    env=np.exp(-z*z)*np.clip((xx-855)/62,0,1)*np.clip((1155-xx)/60,0,1)
    scope=(xx>835)&(xx<1155)&(yy>350)&(yy<505)
    def g(center,sigma): return np.exp(-((yy-center)/sigma)**2)
    def sd(center): return yy-center
    fold=env*(25*g(ridge,5.1)-37*g(ridge+9,6.2)+10*g(lo,5)-15*g(lo+8,7.8))
    # Two families of short yarn marks, deflected and compressed on the slope.
    rng=np.random.default_rng(411)
    marks=Image.new("L",(w,h),128)
    pen=ImageDraw.Draw(marks)
    density=env*(.8*g(ridge,20)+.43*g(lo,15))
    p_field=sd(ridge)
    for i in range(2700):
        x=int(rng.integers(836,1155))
        y=int(rng.integers(351,505))
        intensity=float(density[y,x])
        if rng.random()>intensity: continue
        p=p_field[y,x]
        angle=(-.55 if i%3 else .79)+.32*np.tanh(p/7)
        length=float(rng.uniform(1.7,6.1))*(1-.35*np.exp(-((p-8)/5)**2))
        shade=int(np.clip(128+rng.uniform(-47,39),0,255))
        pen.line((x,y,x+np.cos(angle)*length,y+np.sin(angle)*length),fill=shade,width=1)
    marks=np.asarray(marks,dtype=float)-128.
    delta=(fold+marks*.72)*scope*(a[:,:,3]/255.)
    a[:,:,:3]=np.uint8(np.clip(np.round(a[:,:,:3].astype(float)+delta[:,:,None]),0,255))
    assert np.array_equal(a[:,:,3],np.asarray(im)[:,:,3])
    return Image.fromarray(a)

def read_ora(path):
    with ZipFile(path) as a:
        payload={n:a.read(n) for n in a.namelist()}
    tree=ET.fromstring(payload["stack.xml"])
    return payload,list(tree.find("stack"))

def bytes_png(im):
    t=BytesIO();im.save(t,format="PNG");return t.getvalue()

def rebuild(src):
    payload,layers=read_ora(src)
    target=next(l.get("src") for l in layers if l.get("name")=="Manta")
    im=Image.open(BytesIO(payload[target])).convert("RGBA")
    payload[target]=bytes_png(make_fold(im))
    before=Image.open(BytesIO(payload["mergedimage.png"])).convert("RGBA")
    after=Image.new("RGBA",before.size)
    for l in reversed(layers): after.alpha_composite(Image.open(BytesIO(payload[l.get("src")])).convert("RGBA"))
    a,b=np.asarray(before),np.asarray(after)
    y,x=np.where(np.any(a!=b,axis=2))
    assert x.size and 835<x.min()<=x.max()<1155 and 350<y.min()<=y.max()<505
    print(f"visible changes: {x.size}; box: {x.min()} {y.min()} {x.max()} {y.max()}")
    payload["mergedimage.png"]=bytes_png(after)
    thumb=after.copy();thumb.thumbnail((256,256));payload["Thumbnails/thumbnail.png"]=bytes_png(thumb)
    return before,after,payload

def compare(original,before,after):
    b=Image.new("RGB",(1510,660),"#f3efe6")
    d=ImageDraw.Draw(b)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((25,18),"Manta · un pliegue bajo la suela",font=ff(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",original,(1100,450,1766,765)),
                            (522,"Nuestro montaje · antes",before,(817,327,1305,579)),
                            (1019,"Prueba · pliegue nuevo",after,(817,327,1305,579))):
        d.text((x,68),label,font=ff(21),fill="#3e342a")
        small=im.convert("RGB");small.thumbnail((463,242));b.paste(small,(x,107))
        c=im.crop(zone).convert("RGB")
        c=c.resize((455,round(455*c.height/c.width)),Image.Resampling.LANCZOS)
        b.paste(c,(x,361))
    d.text((25,621),"Original separado. El dibujo cambia solo en un pliegue; se mantienen suela, piedras, cuenco y cordel.",font=ff(17),fill="#51463b")
    return b

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("montage",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path,help="used only in the review sheet")
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    before,after,payload=rebuild(a.montage)
    with ZipFile(a.out/"CUENCO_MONTAJE_ESTUDIO.ora","w") as z:
        z.writestr("mimetype",payload.pop("mimetype"),compress_type=ZIP_STORED)
        for n,v in payload.items():z.writestr(n,v)
    after.convert("RGB").save(a.out/"CUENCO_MONTAJE_ESTUDIO.jpg",quality=94,optimize=True)
    if a.reference:
        with Image.open(a.reference) as ref:
            compare(ref,before,after).save(a.out/"MANTA_PLIEGUE_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
