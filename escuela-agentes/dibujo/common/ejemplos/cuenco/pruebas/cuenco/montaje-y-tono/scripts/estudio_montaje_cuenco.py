#!/usr/bin/env python3
"""Provisional study. The input directory contains only our triptych layers and old base.
The optional reference is displayed only in a separate editorial comparison."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter

W,H=1320,646
def png(im):
    o=BytesIO(); im.save(o,format="PNG");return o.getvalue()
def open_layer(folder,name):
    im=Image.open(folder/name).convert("RGBA")
    assert im.size==(W,H),name
    return im

def shadow_from_contact(points, color, xspread, yspread):
    m=Image.new("L",(W,H)); d=ImageDraw.Draw(m)
    for x,y,strength in points:
        d.ellipse((x-xspread,y-yspread,x+xspread,y+yspread),fill=int(strength))
    m=m.filter(ImageFilter.GaussianBlur(max(2,round(yspread*.8))))
    layer=Image.new("RGBA",(W,H),color);layer.putalpha(m)
    return layer

def warp_rope(im):
    # Re-seat only the high end of the existing braid on the wooden neck.
    a=np.asarray(im).copy()
    for x in range(510,735):
        dy=float(np.interp(x,[510,543,575,606,643,680,709,726,735],[0,4,13,22,25,24,28,30,30]))
        sub=im.crop((x,0,x+1,275))
        a[:275,x:x+1,:]=np.asarray(sub.transform(sub.size,Image.Transform.AFFINE,
             (1.,0.,0.,0.,1.,-dy),Image.Resampling.BICUBIC))
    return Image.fromarray(a)

def split_rope(rope):
    a=np.asarray(rope).copy()
    b=a.copy()
    # Hide the upper-right turn behind the wooden collar; leave the front run in front.
    yy,xx=np.ogrid[:H,:W]
    mask=np.clip((xx-711)/12,0,1)*np.clip((232-yy)/12,0,1)
    a[:,:,3]=np.rint(a[:,:,3]*(1-mask)).astype("uint8")
    b[:,:,3]=np.rint(b[:,:,3]*mask).astype("uint8")
    return Image.fromarray(b),Image.fromarray(a)

def render(folder):
    with ZipFile(folder/"ESCUELA_DIBUJO_CUENCO_COMPLETO.ora") as z:
        old=z.read("mergedimage.png")
        work={i:Image.open(BytesIO(z.read(f"data/layer{i}.png"))).convert("RGBA") for i in [0,1,2,4]}
    foot=open_layer(folder,"PIE_CAPA_1320x646.png")
    bowl=open_layer(folder,"CUENCO_VOLCADO_CAPA_1320x646.png")
    bowl_shadow=open_layer(folder,"CUENCO_VOLCADO_SOMBRA_1320x646.png")
    rope=open_layer(folder,"CORDEL_CAPA_1320x646.png")
    rope_shadow=warp_rope(open_layer(folder,"CORDEL_SOMBRA_1320x646.png"))
    b,s=split_rope(warp_rope(rope))
    # Contact on the collar belongs above the wood, not in the ground shadow.
    col_y,col_x=np.ogrid[:H,:W]
    face=(col_x>=562)&(col_x<=716)&(col_y<263)
    alpha=np.asarray(s.getchannel("A"))
    drop=Image.new("L",(W,H))
    drop.paste(Image.fromarray(alpha),(0,4))
    contact_bowl=Image.new("RGBA",(W,H),(62,52,43))
    shade=np.array(drop.filter(ImageFilter.GaussianBlur(2.2)),dtype=float)
    shade*=face*(np.asarray(bowl.getchannel("A"))/255)*.48
    contact_bowl.putalpha(Image.fromarray(np.uint8(shade)))
    a=np.asarray(foot.getchannel("A"))
    outline=[]
    for x in range(890,1294,4):
        rows=np.flatnonzero(a[260:,x]>140)
        if rows.size:
            y=int(rows[-1]+260)
            outline.append((x,y+3,np.interp(x,[890,920,1010,1180,1295],[63,95,85,54,23])))
    contact=shadow_from_contact(outline,(49,43,38),9,5)
    diffuse=shadow_from_contact([(x+5,y+7,z*.54) for x,y,z in outline],(62,54,46),20,15)
    stoneshadow=shadow_from_contact([(x,247+4*np.sin((x-135)/155*np.pi),65) for x in range(137,282,5)]+
                                   [(x,543+4*np.sin((x-914)/141*np.pi),77) for x in range(910,1044,5)],(60,52,43),13,8)
    # The discarded old combined shadow is not part of this stack.
    layers=[("Papel",work[0]),("Camino",work[1]),("Manta",work[2]),("Contacto piedras",stoneshadow),
            ("Sombra difusa del pie",diffuse),("Contacto de la suela",contact),
            ("Sombra del cuenco",bowl_shadow),("Sombra del cordel",rope_shadow),
            ("Piedras",work[4]),("Tramo posterior del cordel",b),("Cuenco",bowl),
            ("Contacto del cordel en la madera",contact_bowl),("Tramo visible del cordel",s),("Pie y sandalia",foot)]
    merged=Image.new("RGBA",(W,H))
    for _,im in layers: merged.alpha_composite(im)
    return merged,layers,Image.open(BytesIO(old))

def save_ora(path,merged,layers):
    root=ET.Element("image",w=str(W),h=str(H),version="0.0.3",name="Cuenco · primer montaje de trabajo")
    stack=ET.SubElement(root,"stack")
    with ZipFile(path,"w") as z:
        z.writestr("mimetype","image/openraster",compress_type=ZIP_STORED)
        for i,(name,im) in enumerate(reversed(layers)):
            dest=f"data/layer{i}.png";z.writestr(dest,png(im))
            ET.SubElement(stack,"layer",name=name,src=dest,x="0",y="0",opacity="1.0",visibility="visible",**{"composite-op":"svg:src-over"})
        z.writestr("stack.xml",ET.tostring(root,encoding="utf-8"))
        z.writestr("mergedimage.png",png(merged))
        thumb=merged.copy();thumb.thumbnail((256,256));z.writestr("Thumbnails/thumbnail.png",png(thumb))
    with ZipFile(path) as z:
        assert not z.testzip() and len(ET.fromstring(z.read("stack.xml")).find("stack"))==len(layers)
        assert np.array_equal(np.asarray(merged),np.asarray(Image.open(z.open("mergedimage.png"))))

def plate(ref,study):
    # Crop only for separate side-by-side review. Never used by render().
    w,h=1300,818
    b=Image.new("RGB",(w,h),"#f3efe6")
    d=ImageDraw.Draw(b)
    font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((25,18),"La escena al lado del original",font=font(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",ref,(1215,245,1770,595)),
                            (664,"Nuestro estudio · primer montaje",study,(873,160,1305,437))):
        d.text((x,72),label,font=font(22),fill="#3e342a")
        small=im.convert("RGB");small.thumbnail((612,310))
        b.paste(small,(x,109))
        crop=im.crop(zone).convert("RGB");crop=crop.resize((510,round(510*crop.height/crop.width)),Image.Resampling.LANCZOS)
        d.text((x,444),"Recorte para observar cuero, apoyo y dedos",font=font(16),fill="#3e342a")
        b.paste(crop,(x,471))
    return b

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path,help="optional; only for the side-by-side inspection plate")
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    merged,layers,_=render(args.folder)
    merged.convert("RGB").save(args.out/"CUENCO_MONTAJE_ESTUDIO.jpg",quality=94,optimize=True)
    save_ora(args.out/"CUENCO_MONTAJE_ESTUDIO.ora",merged,layers)
    if args.reference:
        with Image.open(args.reference) as ref:
            plate(ref,merged).save(args.out/"CUENCO_ORIGINAL_Y_ESTUDIO.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
