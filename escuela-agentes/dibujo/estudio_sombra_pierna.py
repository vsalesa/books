#!/usr/bin/env python3
"""Independent shin shadow study; input is our existing RGBA foot, not the reference."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def make_shadow(base):
    src = np.asarray(base).copy()
    h,w=src.shape[:2]
    strength = np.zeros((h,w),dtype=np.float64)
    xx=np.arange(w)
    for y in range(160):
        loc=np.flatnonzero(src[y,:,3]>=248)
        if loc.size<30:
            continue
        left,right=loc[0],loc[-1]
        u=(xx-left)/max(1,right-left)
        inside=(u>=0)&(u<=1)&(src[y,:,3]>=248)
        taper=np.clip(np.minimum((y+1)/25,(160-y)/20),0,1)
        # A broad plane turns away from an upper-right light; keep the adjacent
        # highlight free of paint. Narrow secondary tone only near the ankle.
        wrap=.22*np.exp(-((u-(.16+.04*y/160))/.235)**2)
        hollow=.105*np.exp(-((u-.76)/.155)**2-((y-132)/31)**2)
        strength[y]=np.where(inside,taper*(wrap+hollow),0)
    color=np.array([104,99,94],dtype=np.uint8)
    rgba=np.zeros_like(src)
    rgba[:,:,:3]=color
    rgba[:,:,3]=np.rint(strength * 255).astype(np.uint8)
    layer=Image.fromarray(rgba)
    edited=np.asarray(Image.alpha_composite(base,layer)).copy()
    edited[:,:,3]=src[:,:,3]
    assert np.array_equal(edited[:,:,3],src[:,:,3])
    ys,xs=np.where(np.any(edited!=src,axis=2))
    assert 0<ys.size and 0<=ys.min() <= ys.max()<160 and xs.min()>1138
    print(f"{ys.size} pixels changed; (xmin,ymin,xmax,ymax)=({xs.min()},{ys.min()},{xs.max()},{ys.max()}); alpha unchanged")
    return layer,Image.fromarray(edited)

def board(before,after,shadow):
    paper="#f6f1e7"
    out=Image.new("RGB",(1220,768),paper)
    d=ImageDraw.Draw(out)
    try:
        regular="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        bold="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        title=ImageFont.truetype(bold,28); lab=ImageFont.truetype(bold,20)
        small=ImageFont.truetype(regular,17)
    except OSError:
        title=lab=small=ImageFont.load_default()
    def flatten(im,rect):
        im=im.crop(rect)
        return Image.alpha_composite(Image.new("RGBA",im.size,paper),im).convert("RGB")
    d.text((25,16),"Pantorrilla y tobillo · estudio de sombra propia",font=title,fill="#302820")
    d.text((25,55),"Misma postura, misma sandalia. La sombra se dibuja en una capa separada.",font=small,fill="#51463b")
    for x,name,im in ((28,"Antes",before),(635,"Con sombra",after)):
        d.text((x,88),name,font=lab,fill="#37302a")
        out.paste(flatten(im,(866,0,1320,445)),(x,118))
        out.paste(flatten(im,(1110,0,1320,177)),(x,566))
    out.paste(flatten(shadow,(1110,0,1320,160)),(478,564))
    d.text((478,538),"Capa de sombra sola",font=small,fill="#51463b")
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("--out",type=Path,default=Path("."))
    args=parser.parse_args()
    base=Image.open(args.input).convert("RGBA")
    if base.size!=(1320,646):
        parser.error("expected the canonical 1320x646 RGBA foot study")
    layer,edited=make_shadow(base)
    args.out.mkdir(exist_ok=True,parents=True)
    layer.save(args.out/"PIERNA_SOMBRA_CAPA_1320x646.png",optimize=True)
    board(base,edited,layer).save(args.out/"PIERNA_SOMBRA_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
