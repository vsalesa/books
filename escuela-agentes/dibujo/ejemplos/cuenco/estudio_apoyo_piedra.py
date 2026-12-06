#!/usr/bin/env python3
"""Try the new front stone in our own study, keeping every other drawing layer unchanged."""
import argparse
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_STORED
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont

def png(im):
    b=BytesIO();im.save(b,format="PNG");return b.getvalue()

def shadow(previous,stone):
    w,h=previous.size
    clean=previous.copy()
    clean.paste((0,0,0,0),(800,0,w,h))
    alpha=np.asarray(stone.getchannel("A"))
    anchors=[]
    for x in range(919,1018,2):
        hit=np.flatnonzero(alpha[470:570,x]>140)
        if hit.size:
            y=int(hit.max()+470)
            k=max(0.,1-((x-960)/55)**2)
            anchors.append((x,y,k))
    assert len(anchors)>25
    def from_stamps(rx,ry,blur,dx,dy,power,color):
        alpha=Image.new("L",(w,h))
        draw=ImageDraw.Draw(alpha)
        for x,y,k in anchors:
            x+=dx; y+=dy
            draw.ellipse((x-rx,y-ry,x+rx,y+ry),fill=round(power*k))
        shade=Image.new("RGBA",(w,h),color)
        shade.putalpha(alpha.filter(ImageFilter.GaussianBlur(blur)))
        return shade
    clean.alpha_composite(from_stamps(17,9,7.,-11,6,107,(69,59,48)))
    clean.alpha_composite(from_stamps(6,4,2.,-3,1,156,(48,40,33)))
    assert np.array_equal(np.asarray(clean)[:,:800],np.asarray(previous)[:,:800])
    return clean

def run(origin,new_stone,out):
    with ZipFile(origin) as old:
        payload={n:old.read(n) for n in old.namelist()}
    stack=list(ET.fromstring(payload["stack.xml"]).find("stack"))
    files={l.get("name"):l.get("src") for l in stack}
    before=Image.open(BytesIO(payload["mergedimage.png"])).convert("RGBA")
    stone=Image.open(new_stone).convert("RGBA")
    assert before.size==stone.size==(1320,646)
    old_stone=Image.open(BytesIO(payload[files["Piedras"]])).convert("RGBA")
    assert np.array_equal(np.asarray(old_stone)[:,:800],np.asarray(stone)[:,:800])
    cast=Image.open(BytesIO(payload[files["Contacto piedras"]])).convert("RGBA")
    payload[files["Piedras"]]=png(stone)
    payload[files["Contacto piedras"]]=png(shadow(cast,stone))
    after=Image.new("RGBA",stone.size)
    for l in reversed(stack):
        after.alpha_composite(Image.open(BytesIO(payload[l.get("src")])).convert("RGBA"))
    y,x=np.where(np.any(np.asarray(before)!=np.asarray(after),axis=2))
    bounds=(int(x.min()),int(y.min()),int(x.max()),int(y.max()))
    assert 865<=bounds[0]<=bounds[2]<1099 and 422<bounds[1]<=bounds[3]<585,bounds
    payload["mergedimage.png"]=png(after)
    thumbnail=after.copy();thumbnail.thumbnail((256,256));payload["Thumbnails/thumbnail.png"]=png(thumbnail)
    with ZipFile(out,"w") as new:
        new.writestr("mimetype",payload.pop("mimetype"),compress_type=ZIP_STORED)
        for n,b in payload.items(): new.writestr(n,b)
    with ZipFile(origin) as old,ZipFile(out) as new:
        assert not new.testzip()
        changed=[name for name in old.namelist() if old.read(name)!=new.read(name)]
        assert set(changed)=={files["Piedras"],files["Contacto piedras"],"mergedimage.png","Thumbnails/thumbnail.png"},changed
    print(len(x),"visible pixels",bounds,"changed files",changed)
    return before,after

def compare(ref,before,after):
    out=Image.new("RGB",(1510,710),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((24,16),"Composición · la piedra vuelve a la manta",font=ff(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",ref,(1172,598,1519,815)),
                            (522,"Nuestro montaje · antes",before,(850,420,1098,580)),
                            (1020,"Piedra revisada + apoyo",after,(850,420,1098,580))):
        d.text((x,78),label,font=ff(21),fill="#3e342a")
        small=im.convert("RGB");small.thumbnail((463,242));out.paste(small,(x,112))
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((455,round(455*crop.height/crop.width)),Image.Resampling.LANCZOS)
        out.paste(crop,(x,365))
    d.text((24,342),"Recortes de observación · mismos anchos de presentación",font=ff(17),fill="#51463b")
    d.text((24,676),"Solo cambian la piedra delantera y su sombra. Cuenco, cuerda, pie y manta mantienen la versión anterior.",font=ff(17),fill="#51463b")
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("montage",type=Path)
    parser.add_argument("stone",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    if a.montage.resolve()==(a.out/"CUENCO_MONTAJE_ESTUDIO.ora").resolve():
        parser.error("output must not overwrite the baseline")
    b,c=run(a.montage,a.stone,a.out/"CUENCO_MONTAJE_ESTUDIO.ora")
    c.convert("RGB").save(a.out/"CUENCO_MONTAJE_ESTUDIO.jpg",quality=94,optimize=True)
    if a.reference:
        with Image.open(a.reference) as ref:
            compare(ref,b,c).save(a.out/"CUENCO_PIEDRA_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
