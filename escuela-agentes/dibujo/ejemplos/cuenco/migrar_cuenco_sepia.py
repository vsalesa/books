#!/usr/bin/env python3
"""Warm the complete study in an editable OpenRaster without changing shape."""
import argparse
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZIP_STORED
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont

# Measured reference families: let highlights approach ivory, not ochre.
ANCHORS=np.array([[0,0,0],[69,64,59],[125,117,110],[178,169,163],
                [184,178,172],[237,232,229],[255,253,250]],dtype=float)
W=np.array([.299,.587,.114])
KEY=ANCHORS@W
SHIFT=ANCHORS-KEY[:,None]

def sepia(im):
    a=np.asarray(im).copy()
    y=a[:,:,:3]@W
    out=y[:,:,None]+np.stack([np.interp(y,KEY,SHIFT[:,k]) for k in range(3)],axis=2)
    a[:,:,:3]=np.clip(np.round(out),0,255).astype('uint8')
    return Image.fromarray(a)

def byte(im):
    b=BytesIO();im.save(b,format="PNG",optimize=True);return b.getvalue()

def migrate(filename,cloth_path,dest):
    with ZipFile(filename) as z:
        xml=z.read("stack.xml")
        root=ET.fromstring(xml)
        nodes=list(root.find("stack"))
        size=int(root.get("w")),int(root.get("h"))
        before=Image.new("RGBA",size);after=Image.new("RGBA",size);layers={}
        cloth=Image.open(cloth_path).convert("RGBA")
        for el in reversed(nodes):
            src=el.get("src")
            base=Image.open(BytesIO(z.read(src))).convert("RGBA")
            im=cloth if el.get("name")=="Manta" else base
            assert np.array_equal(np.asarray(base)[:,:,3],np.asarray(im)[:,:,3])
            assert el.get("x")=="0" and el.get("y")=="0" and el.get("opacity")=="1.0"
            b=sepia(im)
            assert np.array_equal(np.asarray(im)[:,:,3],np.asarray(b)[:,:,3])
            before.alpha_composite(im);after.alpha_composite(b)
            layers[src]=byte(b)
        th=after.copy();th.thumbnail((256,256))
        with ZipFile(dest,"w",compression=ZIP_STORED) as out:
            out.writestr("mimetype","image/openraster")
            out.writestr("stack.xml",xml)
            for name,b in layers.items():out.writestr(name,b)
            out.writestr("mergedimage.png",byte(after))
            out.writestr("Thumbnails/thumbnail.png",byte(th))
    e=np.abs(np.asarray(after)[:,:,:3]@W-np.asarray(before)[:,:,:3]@W)
    assert e.max()<3 and len(layers)==18
    print("Editable layers",len(layers),"lightness error: mean",round(float(e.mean()),4),"max",round(float(e.max()),4))
    with ZipFile(dest) as out:
        assert out.testzip() is None
        assert np.array_equal(np.asarray(Image.open(BytesIO(out.read("mergedimage.png")))),np.asarray(after))
    return before,after

def sample(im,box):
    a=np.asarray(im.crop(box).convert("RGB")).reshape(-1,3)
    return list(np.median(a,axis=0).astype(int))

def plate(ref,b,a):
    o=Image.new("RGB",(1510,660),"#faf7f4")
    d=ImageDraw.Draw(o);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Cuenco · migración a sepia claro",font=font(31),fill="#342b23")
    for j,(im,label) in enumerate(zip((ref,b,a),("Original · referencia","Estudio anterior","Estudio · sepia claro"))):
        sx=20+j*498;d.text((sx,64),label,font=font(19),fill="#3e342a")
        for sy,region in [(98,(0,0,*im.size)),(385,(448,261,1166,641) if not j else (332,194,854,470))]:
            c=im.crop(region).convert("RGB")
            o.paste(c.resize((470,round(470*c.height/c.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,348),"Mismo dibujo de estudio. Cambia la temperatura del gris, no el volumen.",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--cloth",required=True,type=Path);p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    b,c=migrate(a.montage,a.cloth,a.out/"CUENCO_MONTAJE_SEPIA.ora")
    c.convert("RGB").save(a.out/"CUENCO_MONTAJE_SEPIA.jpg",quality=97,optimize=True)
    with Image.open(a.reference) as r:plate(r,b,c).save(a.out/"CUENCO_SEPIA_COMPARATIVA.jpg",quality=95,optimize=True)
    for label,box in [("papel",(815,26,870,51)),("manta",(182,376,208,395)),("madera",(595,283,677,330))]:
        print(label,sample(b,box),sample(c,box))
