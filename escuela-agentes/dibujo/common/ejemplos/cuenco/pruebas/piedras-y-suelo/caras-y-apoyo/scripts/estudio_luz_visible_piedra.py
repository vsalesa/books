#!/usr/bin/env python3
"""Correct the stone shoulder and redistribute light in a separate pass."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import estudio_forma_piedra as form

def moderate_shape(layer):
    src=np.asarray(layer).copy()
    x0,y0,x1,y1=form.BOX
    h,w=src.shape[:2]
    cols=np.arange(x0,x1,dtype=float)
    changed=src.copy()
    old_y=form.OLD_Y
    new_y=old_y+.46*(form.NEW_Y-old_y)
    old=src.astype(np.float32)
    old[:,:,:3]*=old[:,:,3:4]/255.
    for y in range(y0,y1):
        yf=float(np.interp(y,new_y,old_y))
        ya=int(yf); yb=min(ya+1,h-1); fy=yf-ya
        blended=old[ya]*(1-fy)+old[yb]*fy
        support=np.flatnonzero(blended[x0:x1,3]>90)+x0
        if not len(support):
            changed[y,x0:x1]=0
            continue
        lo,hi=float(support[0]),float(support[-1])
        dy=.48*float(np.interp(y,[419,433,444,454,465,478,494,505,520,535,548,566],[0,0,-2,-7,-9,-8,-4,0,2,2,0,0]))
        dz=.48*float(np.interp(y,[419,433,445,455,470,482,493,505,520,536,548,566],[0,0,3,7,8,2,-4,-9,-11,-6,0,0]))
        piv=np.array([x0,lo-4,hi+4,x1-1])
        target=piv+np.array([0,dy,dz,0])
        assert (np.diff(target)>0).all()
        lookup=np.interp(cols,target,piv)
        res=np.stack([np.interp(lookup,np.arange(w),blended[:,i]) for i in range(4)],axis=1)
        res[:,:3]=np.divide(res[:,:3]*255.,res[:,3:4],out=np.zeros_like(res[:,:3]),where=res[:,3:4]>0)
        changed[y,x0:x1]=np.uint8(np.clip(np.rint(res),0,255))
    def stats(ar):
        v,u=np.where(ar[y0:y1,x0:x1,3]>90)
        return (int(u.max()-u.min()+1),int(v.max()-v.min()+1),int(v.max()+y0))
    print("old width,height,base",stats(src),"new width,height,base",stats(changed))
    return Image.fromarray(changed)

def relight(im):
    a=np.asarray(im).copy()
    h,w=a.shape[:2]
    yy,xx=np.ogrid[:h,:w]
    keep=(xx>889)&(xx<1058)&(yy>439)&(yy<528)
    vis=np.clip((a[:,:,3].astype(float)-142.)/102.,0,1)
    def smooth(n):
        n=np.clip(n,0.,1.);return n*n*(3.-2.*n)
    def ray(tip,root_y,tip_y,radius,power,curve):
        v=np.clip((1012.-xx)/(1012.-tip),0,1)
        yc=root_y+(tip_y-root_y)*v+curve*np.sin(np.pi*v)
        width=radius*(1.-.52*v)
        env=smooth((xx-tip)/18.)*smooth((1048.-xx)/18.)
        return power*np.exp(-((yy-yc)/width)**2)*env
    # A shared lit plane on the right, with three asymmetric tonal bridges.
    # Do not let grain hide the medial tones; avoid line-shaped edges.
    branches=np.maximum.reduce((ray(919,461,449,11.,27.,-2.),
                                ray(914,470,474,13.5,31.,4.),
                                ray(928,482,499,9.3,19.,3.)))
    main=7*np.exp(-((xx-1011)/30.)**2-((yy-466)/25.)**2)
    trough=ray(926,476,460,6.6,19.,1.)+ray(933,485,488,6.5,17.,4.)
    dark=5*np.exp(-((xx-948)/32.)**2-((yy-507)/14.)**2)
    d=(branches+main-trough-dark)*keep*vis
    tone=a[:,:,:3].astype(float)
    smooth_im=np.asarray(im.filter(ImageFilter.GaussianBlur(2.2)))[:,:,:3].astype(float)
    # A small recovery of local values only inside the lit transitions. Grain
    # remains visible and the geometry and ground layers cannot be altered.
    quiet=np.clip((branches-10.)/42.,0.,.29)*keep*vis
    lit=tone+quiet[:,:,None]*(smooth_im-tone)+d[:,:,None]
    lit=np.where(d[:,:,None]>0,np.maximum(tone,np.minimum(lit,237.)),lit)
    out=a.copy()
    out[:,:,:3]=np.uint8(np.clip(np.rint(lit),0,255))
    assert np.array_equal(a[:,:,3],out[:,:,3])
    ys,xs=np.where(np.any(a!=out,axis=2))
    bounds=(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max()))
    assert xs.size and bounds[0]>889 and bounds[1]>439 and bounds[2]<1058 and bounds[3]<528
    change=np.abs(out[:,:,:3].astype(float)-tone).mean(2)[ys,xs]
    print("light-only edits",xs.size,"box",bounds,"alpha identical", "real max",round(float(change.max()),2),"95pct",round(float(np.percentile(change,95)),2),"10+ levels",int(np.sum(change>=10)))
    return Image.fromarray(out)

def plate(ref,prior,shape,final):
    out=Image.new("RGB",(1510,660),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((25,18),"Piedra · luz visible, hombro menos redondo",font=ff(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",ref,(1180,608,1515,803)),
                           (397,"Ensayo anterior",prior,(850,414,1095,578)),
                           (770,"Solo contorno corregido",shape,(850,414,1095,578)),
                           (1143,"Contorno + luz en la piedra",final,(850,414,1095,578))):
        d.text((x,82),label,font=ff(20),fill="#3e342a")
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((342,round(342*crop.height/crop.width)),Image.Resampling.LANCZOS)
        out.paste(crop,(x,125))
    d.text((25,400),"Recorte de control: misma escala y sin mapa amplificado.",font=ff(18),fill="#51463b")
    for x,im in ((770,shape),(1143,final)):
        crop=im.crop((913,440,1031,511)).convert("RGB").resize((284,171),Image.Resampling.LANCZOS)
        out.paste(crop,(x,429))
    d.text((25,619),"La expresión del plano sale del salto de claro a media tinta, sin añadir líneas.",font=ff(17),fill="#51463b")
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("montage",type=Path)
    parser.add_argument("rough_stone",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    parser.add_argument("--previous",type=Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    base=Image.open(a.rough_stone).convert("RGBA")
    if base.size!=(1320,646):parser.error("expected a 1320x646 study layer")
    shape=moderate_shape(base)
    final=relight(shape)
    shape.save(a.out/"PIEDRAS_HOMBRO_CAPA_1320x646.png",optimize=True)
    final.save(a.out/"PIEDRAS_LUZ_VISIBLE_CAPA_1320x646.png",optimize=True)
    if a.reference and a.previous:
        with Image.open(a.reference) as ref, Image.open(a.previous) as old:
            plate(ref,form.compose(a.montage,old.convert("RGBA")),form.compose(a.montage,shape),form.compose(a.montage,final)).save(
                 a.out/"PIEDRA_LUZ_VISIBLE_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
