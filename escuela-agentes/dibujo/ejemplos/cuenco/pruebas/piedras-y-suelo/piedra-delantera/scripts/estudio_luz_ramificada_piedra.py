#!/usr/bin/env python3
"""Independent branched light on the front stone; no reference pixels enter the drawing."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont

def directional_light(layer):
    a=np.asarray(layer).copy()
    h,w=a.shape[:2]
    yy,xx=np.ogrid[:h,:w]
    keep=(xx>889)&(xx<1058)&(yy>439)&(yy<527)
    visible=np.clip((a[:,:,3].astype(float)-142.)/102.,0,1)
    def softstep(n):
        n=np.clip(n,0.,1.);return n*n*(3.-2.*n)
    def lane(tip,root_y,tip_y,radius,value,curve):
        v=np.clip((1006.-xx)/(1006.-tip),0,1)
        yc=root_y+(tip_y-root_y)*v+curve*np.sin(np.pi*v)
        width=radius*(1.-.49*v)
        range_x=softstep((xx-tip)/18.)*softstep((1032.-xx)/26.)
        return value*np.exp(-((yy-yc)/width)**2)*range_x
    # Unequal paths emerging from the large lit face. Maximum rather than
    # addition at junctions prevents a white spot or three traced lines.
    a1=lane(923,454,444,8.6,13.,-2.)
    a2=lane(917,464,478,12.,16.,3.)
    a3=lane(931,477,501,9.3,9.,5.)
    open_light=np.maximum.reduce((a1,a2,a3))
    # A muted halftone between planes hints at their different normals, not a cut.
    rests=lane(933,460,459,5.8,10.5,1.)+lane(943,470,490,6.1,8.4,4.)
    delta=(open_light-rests)*visible*keep
    tone=a[:,:,:3].astype(float)
    target=tone+delta[:,:,None]
    target=np.where(delta[:,:,None]>0,np.maximum(tone,np.minimum(target,242.0)),target)
    out=a.copy()
    out[:,:,:3]=np.uint8(np.clip(np.round(target),0,255))
    assert np.array_equal(a[:,:,3],out[:,:,3])
    ys,xs=np.where(np.any(a!=out,axis=2))
    bounds=(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max()))
    assert xs.size and bounds[0]>889 and bounds[1]>439 and bounds[2]<1058 and bounds[3]<527
    print("changed",xs.size,"box",bounds,"alpha identical", "max tonal change",float(abs(delta).max()))
    return Image.fromarray(out)

def compose(ora,stone):
    with ZipFile(ora) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        out=Image.new("RGBA",stone.size)
        for node in reversed(stack):
            name=node.get("name")
            layer=stone if name=="Piedras" else Image.open(BytesIO(z.read(node.get("src")))).convert("RGBA")
            out.alpha_composite(layer)
    return out

def plate(ref,before,after):
    out=Image.new("RGB",(1510,720),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((25,18),"Piedra · tres transiciones de luz hacia la izquierda",font=ff(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",ref,(1180,608,1515,803)),
                           (523,"Nuestro degradado · antes",before,(850,414,1095,578)),
                           (1022,"Ensayo · claros que giran",after,(850,414,1095,578))):
        d.text((x,82),label,font=ff(21),fill="#3e342a")
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((455,round(455*crop.height/crop.width)),Image.Resampling.LANCZOS)
        out.paste(crop,(x,125))
    d.text((25,466),"Los claros tienen anchura, intensidad y longitud distintas. No se toca la silueta ni la sombra del suelo.",font=ff(17),fill="#51463b")
    # Diagnostic map of the light change only; not part of the drawing.
    box=(908,435,1040,513)
    bb=np.asarray(before.crop(box),dtype=np.int16)[:,:,:3]
    aa=np.asarray(after.crop(box),dtype=np.int16)[:,:,:3]
    delta=np.mean(aa-bb,axis=2)
    base=np.array([86.,84.,81.])
    ramp=np.broadcast_to(base,delta.shape+(3,)).copy()
    ramp+=np.maximum(delta,0)[:,:,None]*np.array([9.8,9.3,7.4])
    ramp+=np.maximum(-delta,0)[:,:,None]*np.array([-4.4,-3.3,1.7])
    diag=Image.fromarray(np.uint8(np.clip(ramp,0,255)))
    diag=diag.resize((329,194),Image.Resampling.BICUBIC)
    out.paste(diag,(25,505))
    d.text((378,553),"Mapa del cambio de luz, amplificado para verlo.",font=ff(18),fill="#51463b")
    d.text((378,590),"Los claros no deben parecer tres rayas pintadas sobre la piedra.",font=ff(17),fill="#51463b")
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("montage",type=Path)
    parser.add_argument("stone_layer",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    base=Image.open(a.stone_layer).convert("RGBA")
    if base.size!=(1320,646):parser.error("expected a 1320x646 study layer")
    lit=directional_light(base)
    lit.save(a.out/"PIEDRAS_LUZ_RAMIFICADA_CAPA_1320x646.png",optimize=True)
    if a.reference:
        with Image.open(a.reference) as ref:
            plate(ref,compose(a.montage,base),compose(a.montage,lit)).save(
                 a.out/"PIEDRA_LUZ_RAMIFICADA_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
