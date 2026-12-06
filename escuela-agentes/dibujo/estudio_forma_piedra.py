#!/usr/bin/env python3
"""Round the front stone's macro silhouette while retaining its small mineral facets.
The reference is used only to make a review plate, not in the shape transform."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter

W,H=1320,646
BOX=(850,419,1095,566)
OLD_Y=np.array([420,445,450,460,470,478,490,505,520,535,550,564])
NEW_Y=np.array([420,433,439,452,465,475,489,505,520,535,550,564])
def reshape_layer(layer):
    src=np.asarray(layer).copy()
    alpha=src[:,:,3]
    x0,y0,x1,y1=BOX
    cols=np.arange(x0,x1,dtype=float)
    changed=src.copy()
    # Geometry is asymmetric: fill the upper left shoulder and pull in
    # the pointed lower right. Keep the low anchor at the same height.
    old=src.astype(np.float32)
    old[:,:,:3]*=old[:,:,3:4]/255.
    for y in range(y0,y1):
        yf=float(np.interp(y,NEW_Y,OLD_Y))
        ya=int(yf); yb=min(ya+1,H-1); fy=yf-ya
        blended=old[ya]*(1-fy)+old[yb]*fy
        support=np.flatnonzero(blended[x0:x1,3]>90)+x0
        if not len(support):
            changed[y,x0:x1]=0
            continue
        lo,hi=float(support[0]),float(support[-1])
        dy=float(np.interp(y,[419,433,444,454,465,478,494,505,520,535,548,566],[0,0,-2,-7,-9,-8,-4,0,2,2,0,0]))
        dz=float(np.interp(y,[419,433,445,455,470,482,493,505,520,536,548,566],[0,0,3,7,8,2,-4,-9,-11,-6,0,0]))
        pivot=np.array([x0,lo-4,hi+4,x1-1])
        target=pivot+np.array([0,dy,dz,0])
        assert (np.diff(target)>0).all()
        w=np.interp(cols,target,pivot)
        res=np.stack([np.interp(w,np.arange(W),blended[:,i]) for i in range(4)],axis=1)
        res[:,:3]=np.divide(res[:,:3]*255.,res[:,3:4],out=np.zeros_like(res[:,:3]),where=res[:,3:4]>0)
        changed[y,x0:x1]=np.uint8(np.clip(np.rint(res),0,255))
    y,x=np.where(np.any(changed!=src,axis=2))
    assert x.size and x.min()>=x0 and x.max()<x1 and y.min()>=y0 and y.max()<y1
    def stats(ar):
        v,u=np.where(ar[y0:y1,x0:x1,3]>90)
        return (int(u.max()-u.min()+1),int(v.max()-v.min()+1),int(v.max()+y0))
    print("changed",len(x),"box",tuple(int(p) for p in (x.min(),y.min(),x.max(),y.max())),
          "old width,height,base",stats(src),"new width,height,base",stats(changed))
    return Image.fromarray(changed)

def light_faces(layer, accents=True):
    src=np.asarray(layer).copy()
    y,x=np.ogrid[:H,:W]
    # Near-white marks are reserved for a few exposed changes of plane,
    # never distributed over every pore.
    targets=[([(961,445),(972,442),(981,445),(975,450),(965,451)],18),
             ([(983,449),(997,447),(1006,451),(1000,457),(994,458)],20),
             ([(1004,453),(1020,457),(1026,465),(1016,464),(1007,461)],17),
             ([(1008,473),(1028,468),(1034,471),(1032,474),(1024,478),(1017,478)],11),
             ([(975,461),(984,457),(989,460),(986,464),(978,466)],10)]
    marks=Image.new("L",(W,H)); pen=ImageDraw.Draw(marks)
    for polygon,value in targets:
        pen.polygon(polygon,fill=value)
    flats=np.asarray(marks.filter(ImageFilter.GaussianBlur(.52)),dtype=float)
    y0,x0=460,995
    sweep=13*np.exp(-((x-x0)/42)**2-((y-y0)/16)**2)
    turning=9*np.exp(-((x-951)/29)**2-((y-477)/19)**2)
    foot=(x>882)&(x<1060)&(y>437)&(y<506)
    weight=foot*np.clip((src[:,:,3].astype(float)-160)/85,0,1)
    tone=src[:,:,:3].astype(float)
    delta=weight*((flats if accents else 0)+sweep*(1.08 if not accents else 1)-turning)
    target= tone+delta[:,:,None]
    target=np.where(delta[:,:,None]>0,np.maximum(tone,np.minimum(target,250 if accents else 242)),target)
    corrected=src.copy()
    corrected[:,:,:3]=np.uint8(np.clip(np.rint(target),0,255))
    assert np.array_equal(corrected[:,:,3],src[:,:,3])
    ys,xs=np.where(np.any(corrected!=src,axis=2))
    assert xs.size and xs.min()>882 and ys.max()<506
    print("light-only edits",xs.size,"box",tuple(int(p) for p in (xs.min(),ys.min(),xs.max(),ys.max())))
    return Image.fromarray(corrected)

def compose(ora,stone):
    with ZipFile(ora) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        out=Image.new("RGBA",(W,H))
        for el in reversed(stack):
            name=el.get("name")
            im=stone if name=="Piedras" else Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA")
            out.alpha_composite(im)
    return out

def plate(ref,before,after,b_layer,a_layer):
    out=Image.new("RGB",(1510,660),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((25,18),"Piedra delantera · más volumen, menos punta",font=ff(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",ref,(1180,608,1515,803)),
                           (523,"Nuestro estudio · antes",before,(850,414,1095,578)),
                           (1022,"Ensayo · contorno redondeado",after,(850,414,1095,578))):
        d.text((x,82),label,font=ff(21),fill="#3e342a")
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((455,round(455*crop.height/crop.width)),Image.Resampling.LANCZOS)
        out.paste(crop,(x,125))
    d.text((25,488),"Sin textura: el cambio debe",font=ff(18),fill="#51463b")
    d.text((25,519),"leerse solo en la silueta.",font=ff(18),fill="#51463b")
    for x,im in ((588,b_layer),(1090,a_layer)):
        alpha=im.crop(BOX).getchannel("A")
        colored=Image.new("RGB",alpha.size,"#47413a")
        out.paste(colored,(x,464),alpha)
    d.text((25,619),"La base conserva altura. No se repinta el grano ni se cambia la sombra sobre la manta en esta pasada.",font=ff(17),fill="#51463b")
    return out

def light_plate(ref,a,b,c):
    sheet=Image.new("RGB",(1510,580),"#f3efe6")
    d=ImageDraw.Draw(sheet)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((25,18),"Luces de la piedra · claros no son siempre blancos",font=ff(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",ref,(1180,608,1515,803)),
                           (397,"Sin retocar la luz",a,(850,414,1095,578)),
                           (770,"Solo degradado",b,(850,414,1095,578)),
                           (1143,"Degradado + acentos",c,(850,414,1095,578))):
        d.text((x,82),label,font=ff(21),fill="#3e342a")
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((342,round(342*crop.height/crop.width)),Image.Resampling.LANCZOS)
        sheet.paste(crop,(x,125))
    d.text((25,400),"La silueta y el apoyo son idénticos en las tres pruebas. Solo cambia el reparto de claros.",font=ff(17),fill="#51463b")
    d.text((25,436),"El degradado explica el giro. Los acentos se reservan para aristas que sí cortan la luz.",font=ff(17),fill="#51463b")
    return sheet

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("montage",type=Path)
    parser.add_argument("stone_layer",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    base=Image.open(a.stone_layer).convert("RGBA")
    if base.size!=(W,H):parser.error("expected a 1320x646 study layer")
    corrected=reshape_layer(base)
    corrected.save(a.out/"PIEDRAS_FORMA_CAPA_1320x646.png",optimize=True)
    soft=light_faces(corrected, accents=False)
    soft.save(a.out/"PIEDRAS_DEGRADADO_CAPA_1320x646.png",optimize=True)
    lit=light_faces(corrected)
    lit.save(a.out/"PIEDRAS_LUCES_CAPA_1320x646.png",optimize=True)
    if a.reference:
        with Image.open(a.reference) as ref:
            a_view=compose(a.montage,corrected)
            plate(ref,compose(a.montage,base),a_view,base,corrected).save(
                 a.out/"PIEDRA_FORMA_COMPARATIVA.jpg",quality=94,optimize=True)
            light_plate(ref,a_view,compose(a.montage,soft),compose(a.montage,lit)).save(
                 a.out/"PIEDRA_LUCES_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
