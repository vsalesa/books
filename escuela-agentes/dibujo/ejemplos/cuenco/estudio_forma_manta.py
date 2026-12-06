#!/usr/bin/env python3
"""Study the form of one fabric fold, then its light and its support. No new weave/grain."""
import argparse, math
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_STORED
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont

def png(im):
    b=BytesIO();im.save(b,format="PNG");return b.getvalue()

def field(w,h):
    yy,xx=np.ogrid[:h,:w]
    eta=440.-.117*(xx-940)+16.*np.exp(-((xx-1050)/69.)**2)
    distance=yy-eta
    gate=np.clip((xx-840)/88.,0,1)*np.clip((1262-xx)/68.,0,1)
    fold=gate*(np.exp(-(distance/13.)**2))
    edge=np.clip((xx-1060)/108,0,1)
    border=edge*(11.*np.exp(-((yy-449)/18.)**2)-13.*np.exp(-((yy-481)/19.)**2)+8.*np.exp(-((yy-408)/16.)**2))
    # Alter the actual cloth silhouette and move the inherited texture with it.
    return yy,xx,eta,gate,fold,edge,border

def reshape(im):
    raw=np.asarray(im).copy()
    h,w=raw.shape[:2]
    yy,xx,eta,gate,fold,edge,border=field(w,h)
    local=(xx>840)&(xx<1262)&(yy>350)&(yy<548)
    dy=(12.*fold-3.*gate*np.exp(-((yy-(eta+30))/13.)**2))*local
    dx=border*local
    srcx=np.clip(xx-dx,0,w-1.0001)
    srcy=np.clip(yy+dy,0,h-1.0001)
    qx=srcx.astype(int);qy=srcy.astype(int)
    fx=(srcx-qx)[:,:,None];fy=(srcy-qy)[:,:,None]
    premul=raw.astype(float);premul[:,:,:3]*=premul[:,:,3:4]/255.
    sample=premul[qy,qx]*(1-fx)*(1-fy)+premul[qy,qx+1]*fx*(1-fy)+premul[qy+1,qx]*(1-fx)*fy+premul[qy+1,qx+1]*fx*fy
    sample[:,:,:3]=np.divide(sample[:,:,:3]*255.,sample[:,:,3:4],out=np.zeros_like(sample[:,:,:3]),where=sample[:,:,3:4]>0)
    out=raw.copy();out[local]=np.uint8(np.clip(np.rint(sample[local]),0,255))
    return Image.fromarray(out)

def light(im):
    raw=np.asarray(im).copy();h,w=raw.shape[:2]
    yy,xx,eta,gate,fold,_,_=field(w,h)
    gate_y=(yy>350)&(yy<548)
    # A shoulder facing the light above, middle tone across the crest, and a
    # shorter darker turn under it. A flat straight stroke cannot do this.
    value=gate*gate_y*(27*np.exp(-((yy-(eta-13))/10.8)**2)-31*np.exp(-((yy-(eta+3))/8.2)**2)
           +7*np.exp(-((yy-(eta+24))/11.5)**2)-11*np.exp(-((yy-(eta+35))/10.6)**2))
    weight=np.clip((raw[:,:,3].astype(float)-25)/170.,0,1)
    # Quiet the inherited short strokes only in the working area so they don't
    # stand in for the fold's geometry. This is not a new textile pass.
    neutral=np.asarray(im.filter(ImageFilter.GaussianBlur(2.4)))[:,:,:3].astype(float)
    source=raw[:,:,:3].astype(float)
    quiet=gate*gate_y*np.exp(-((yy-eta)/41.)**2)*weight*.64
    raw[:,:,:3]=np.uint8(np.clip(np.rint(source+(neutral-source)*quiet[:,:,None]+value[:,:,None]*weight[:,:,None]),0,255))
    assert np.array_equal(raw[:,:,3],np.asarray(im)[:,:,3])
    return Image.fromarray(raw)

def support(manta):
    w,h=manta.size
    a=np.asarray(manta.getchannel("A"))
    blob=Image.new("L",(w,h));d=ImageDraw.Draw(blob)
    contact=Image.new("L",(w,h));p=ImageDraw.Draw(contact)
    for y in range(377,534,2):
        hit=np.flatnonzero(a[y,1020:1270]>170)
        if not hit.size: continue
        x=int(hit[-1]+1020)
        influence=math.exp(-((y-450)/54)**2)
        lift=math.exp(-((y-442)/18)**2)+.55*math.exp(-((y-410)/11)**2)
        d.ellipse((x-5,y-7,x+12+lift*6,y+11),fill=int((53+35*min(lift,1))*influence))
        p.ellipse((x-1,y-3,x+4,y+4),fill=int(102*(1.-.66*min(lift,1))*influence))
    img=Image.new("RGBA",(w,h),(65,57,51));img.putalpha(blob.filter(ImageFilter.GaussianBlur(6.)))
    rim=Image.new("RGBA",(w,h),(47,42,37));rim.putalpha(contact.filter(ImageFilter.GaussianBlur(1.7)))
    img.alpha_composite(rim)
    return img

def render(origin,dest):
    with ZipFile(origin) as old:
        payload={n:old.read(n) for n in old.namelist()}
    tree=ET.fromstring(payload["stack.xml"]); stack=tree.find("stack")
    node=next(el for el in stack if el.get("name")=="Manta")
    name=node.get("src")
    mat=Image.open(BytesIO(payload[name])).convert("RGBA")
    before=Image.open(BytesIO(payload["mergedimage.png"])).convert("RGBA")
    a=reshape(mat); b=light(a); shade=support(b)
    def mix(layer,shadow=None):
        out=Image.new("RGBA",mat.size)
        for e in reversed(list(stack)):
            if e is node:
                if shadow is not None:out.alpha_composite(shadow)
                out.alpha_composite(layer)
            else:
                out.alpha_composite(Image.open(BytesIO(payload[e.get("src")])).convert("RGBA"))
        return out
    stages=(before,mix(a),mix(b),mix(b,shade))
    assert np.array_equal(np.asarray(mix(mat)),np.asarray(before))
    for aa,bb in zip(stages,stages[1:]):
        ys,xs=np.where(np.any(np.asarray(aa)!=np.asarray(bb),axis=2))
        bounds=tuple(int(i) for i in (xs.min(),ys.min(),xs.max(),ys.max()))
        print(xs.size,bounds)
        assert xs.size>1000 and bounds[0]>830 and bounds[1]>340 and bounds[2]<1290 and bounds[3]<580
    payload[name]=png(b)
    sname="data/manta-contacto-derecha.png"
    payload[sname]=png(shade)
    shnode=ET.Element("layer",name="Apoyo del pliegue derecho",src=sname,x="0",y="0",opacity="1.0",visibility="visible",**{"composite-op":"svg:src-over"})
    stack.insert(list(stack).index(node)+1,shnode)
    payload["stack.xml"]=ET.tostring(tree,encoding="utf-8")
    payload["mergedimage.png"]=png(stages[-1])
    thumb=stages[-1].copy();thumb.thumbnail((256,256));payload["Thumbnails/thumbnail.png"]=png(thumb)
    with ZipFile(dest,"w") as new:
        new.writestr("mimetype",payload.pop("mimetype"),compress_type=ZIP_STORED)
        for n,bits in payload.items():new.writestr(n,bits)
    with ZipFile(origin) as old,ZipFile(dest) as new:
        assert not new.testzip()
        assert {k for k in old.namelist() if old.read(k)!=new.read(k)}=={name,"stack.xml","mergedimage.png","Thumbnails/thumbnail.png"}
    return stages

def compare(ref,ims):
    out=Image.new("RGB",(1570,750),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((24,16),"Manta · perfil, luces y sombras antes de tejer",font=ff(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",ref,(1080,505,1740,831)),
                            (541,"Nuestro montaje · antes",ims[0],(774,374,1305,626)),
                            (1058,"Perfil + luz + apoyo",ims[-1],(774,374,1305,626))):
        d.text((x,73),label,font=ff(21),fill="#3e342a")
        small=im.convert("RGB");small.thumbnail((482,242));out.paste(small,(x,107))
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((455,round(455*crop.height/crop.width)),Image.Resampling.LANCZOS)
        out.paste(crop,(x,378))
    d.text((24,346),"Recorte bajo la suela · bandas de luz y sombra, sin trama nueva",font=ff(17),fill="#51463b")
    d.text((24,680),"La cresta modifica el perfil, la sombra marca el valle y se añade contacto solo donde la tela baja al suelo.",font=ff(17),fill="#51463b")
    return out

def detail(ref,ims):
    out=Image.new("RGB",(1590,480),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((24,16),"Manta · control paso a paso sin trama nueva",font=ff(31),fill="#322a22")
    for i,(label,im) in enumerate(zip(("Original","Antes","Solo perfil","+ Luz y sombra","+ Sombra de apoyo"),(ref,)+ims)):
        x=24+i*314;d.text((x,80),label,font=ff(20),fill="#3e342a")
        zone=(1080,505,1740,831) if i==0 else (822,365,1269,550)
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((290,round(290*crop.height/crop.width)),Image.Resampling.LANCZOS)
        out.paste(crop,(x,116))
    d.text((24,355),"Se conserva una transición suave hacia la forma del resto de la tela.",font=ff(17),fill="#51463b")
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("montage",type=Path);parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    dest=a.out/"CUENCO_MONTAJE_ESTUDIO.ora"
    if a.montage.resolve()==dest.resolve():parser.error("output must not overwrite the baseline")
    ims=render(a.montage,dest)
    ims[-1].convert("RGB").save(a.out/"CUENCO_MONTAJE_ESTUDIO.jpg",quality=94,optimize=True)
    if a.reference:
        with Image.open(a.reference) as ref:
            compare(ref,ims).save(a.out/"MANTA_FORMA_Y_APOYO_COMPARATIVA.jpg",quality=94,optimize=True)
            detail(ref,ims).save(a.out/"MANTA_FORMA_Y_APOYO_ETAPAS.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
