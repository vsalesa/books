#!/usr/bin/env python3
"""Rear stone study derived from our editable montage. Reference is review-only."""
import argparse, math
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_STORED
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont

BOX=(78,117,356,295)
def png(im):
    b=BytesIO();im.save(b,format="PNG");return b.getvalue()

def values(layer):
    src=np.asarray(layer).copy()
    x0,y0,x1,y1=BOX
    cur=np.asarray(layer.crop(BOX))
    h,w=cur.shape[:2]; sy,sx=np.mgrid[:h,:w].astype(float)
    # Left/lower shoulder becomes blunter and the high right end rises.
    u=sx-(216-x0)
    v=sy-(203-y0)
    wy=(sy-(203-y0)-(6.-.122*u)-3.6*np.tanh(u/23))/1.08+(203-y0)
    wx=(sx-(216-x0))/1.025+(216-x0)-3+.022*v
    nx=np.clip(np.floor(wx).astype(int),0,w-2)
    ny=np.clip(np.floor(wy).astype(int),0,h-2)
    dx=np.clip(wx-nx,0,1)[:,:,None];dy=np.clip(wy-ny,0,1)[:,:,None]
    buf=cur.astype(float);buf[:,:,:3]*=buf[:,:,3:4]/255.
    got=buf[ny,nx]*(1-dx)*(1-dy)+buf[ny,nx+1]*dx*(1-dy)+buf[ny+1,nx]*(1-dx)*dy+buf[ny+1,nx+1]*dx*dy
    got[:,:,:3]=np.divide(got[:,:,:3]*255,got[:,:,3:4],out=np.zeros_like(got[:,:,:3]),where=got[:,:,3:4]>0)
    alpha=got[:,:,3]
    x=sx+x0;y=sy+y0
    def gg(cx,cy,rx,ry):
        return np.exp(-((x-cx)/rx)**2-((y-cy)/ry)**2)
    # A lit sloping plateau turning into a sharper right flank, not a pure-white rim.
    crest=212-.37*(x-158)
    slope=np.exp(-((y-crest)/21)**2-((x-217)/83)**2)
    flank=np.exp(-((y-(crest+25))/17)**2-((x-263)/68)**2)
    half=13*slope+8*gg(254,165,49,32)-27*flank-8*gg(151,252,31,20)
    viable=np.clip((alpha-96)/140,0,1)
    f=got.copy()
    f[:,:,:3]+=half[:,:,None]*viable[:,:,None]
    f=np.uint8(np.clip(np.rint(f),0,255))
    src[y0:y1,x0:x1,:]=f
    return Image.fromarray(src)

def rough(layer):
    src=np.asarray(layer).copy(); x0,y0,x1,y1=BOX
    base=src[y0:y1,x0:x1].copy();h,w=base.shape[:2]
    alpha=base[:,:,3]
    yy,xx=np.ogrid[:h,:w]
    d1=Image.new("L",(w,h),128);p=ImageDraw.Draw(d1)
    rng=np.random.default_rng(12606)
    sites=[(62,103,23,17),(91,90,25,15),(120,72,22,17),(141,60,25,14),(175,55,26,12),(203,72,23,16),(164,91,35,16),(115,113,28,12)]
    for i in range(620):
        cx,cy,sx,sy=sites[int(rng.integers(len(sites)))]
        x,y=cx+rng.normal(0,sx*.62),cy+rng.normal(0,sy*.70)
        if not (4<x<w-4 and 4<y<h-4 and alpha[int(y),int(x)]>215):continue
        r=float(rng.uniform(.8,5.5) if i%7 else rng.uniform(4.5,10.6))
        bias=float(rng.uniform(-.45,.42))
        q=[(x-r*.83,y+r*bias),(x-r*.28,y-r*.50),(x+r*.48,y-r*.34),(x+r*.75,y+r*.16),(x+r*.16,y+r*.50)]
        tone=int(128+rng.choice([-1,1])*rng.uniform(5,18))
        p.polygon(q,fill=tone)
        if i%3==0:
            p.line([q[0],q[1],q[2]],fill=int(128+rng.uniform(5,12)),width=1)
        if i%4==0:
            p.line([q[-2],q[-1]],fill=int(128-rng.uniform(6,14)),width=1)
    facets=np.asarray(d1.filter(ImageFilter.GaussianBlur(.35)),float)-128
    coarse=np.asarray(Image.fromarray(rng.integers(87,169,(26,49),dtype=np.uint8)).resize((w,h),Image.Resampling.BICUBIC),float)-128
    pockets=np.exp(-((xx-105)/56)**2-((yy-78)/38)**2)+.7*np.exp(-((xx-191)/31)**2-((yy-82)/28)**2)
    fine=rng.normal(0,1.3,(h,w))*(.4+pockets)
    delta=(facets+coarse*(.08+pockets*.13)+fine)*np.clip((alpha.astype(float)-105)/134,0,1)
    base[:,:,:3]=np.uint8(np.clip(np.rint(base[:,:,:3]+delta[:,:,None]),0,255))
    src[y0:y1,x0:x1]=base
    assert np.array_equal(src[:,:,3],np.asarray(layer)[:,:,3])
    return Image.fromarray(src)

def support(previous,stone):
    w,h=previous.size
    out=previous.copy();out.paste((0,0,0,0),(0,0,450,h))
    alpha=np.asarray(stone.getchannel("A"))
    anchors=[]
    for x in range(125,267,3):
        hit=np.flatnonzero(alpha[210:295,x]>125)
        if hit.size:
            y=int(hit.max()+210)
            k=max(0.,1-((x-169)/105)**2)
            anchors.append((x,y,k))
    assert len(anchors)>25
    def stamps(rx,ry,blur,dx,dy,power,color):
        alpha=Image.new("L",(w,h));p=ImageDraw.Draw(alpha)
        for x,y,k in anchors:
            x+=dx;y+=dy
            p.ellipse((x-rx,y-ry,x+rx,y+ry),fill=int(power*k))
        shade=Image.new("RGBA",(w,h),color)
        shade.putalpha(alpha.filter(ImageFilter.GaussianBlur(blur)))
        return shade
    out.alpha_composite(stamps(20,10,7.3,-10,5,111,(63,54,46)))
    out.alpha_composite(stamps(7,3,2.1,-3,1,152,(46,39,33)))
    assert np.array_equal(np.asarray(out)[:,450:],np.asarray(previous)[:,450:])
    return out

def steps(origin,out):
    with ZipFile(origin) as old:
        payload={n:old.read(n) for n in old.namelist()}
    stack=list(ET.fromstring(payload["stack.xml"]).find("stack"))
    files={l.get("name"):l.get("src") for l in stack}
    prev=Image.open(BytesIO(payload["mergedimage.png"])).convert("RGBA")
    s=Image.open(BytesIO(payload[files["Piedras"]])).convert("RGBA")
    g=Image.open(BytesIO(payload[files["Contacto piedras"]])).convert("RGBA")
    shape=values(s); textured=rough(shape); cast=support(g,textured)
    assert np.array_equal(np.asarray(textured)[:,450:],np.asarray(s)[:,450:])
    def compose(stone,sh):
        im=Image.new("RGBA",prev.size)
        for l in reversed(stack):
            name=l.get("name")
            layer=stone if name=="Piedras" else sh if name=="Contacto piedras" else Image.open(BytesIO(payload[l.get("src")])).convert("RGBA")
            im.alpha_composite(layer)
        return im
    assert np.array_equal(np.asarray(prev),np.asarray(compose(s,g)))
    a=compose(shape,g);b=compose(textured,g);c=compose(textured,cast)
    ranges=[]
    for before,after in ((prev,a),(a,b),(b,c)):
        yy,xx=np.where(np.any(np.asarray(before)!=np.asarray(after),axis=2))
        bounds=tuple(int(x) for x in (xx.min(),yy.min(),xx.max(),yy.max()))
        assert bounds[2]<450 and bounds[3]<340 and bounds[1]>100
        ranges.append((len(xx),bounds))
    print("shape/values, texture, support", ranges)
    payload[files["Piedras"]]=png(textured)
    payload[files["Contacto piedras"]]=png(cast)
    payload["mergedimage.png"]=png(c)
    thumb=c.copy();thumb.thumbnail((256,256));payload["Thumbnails/thumbnail.png"]=png(thumb)
    with ZipFile(out,"w") as new:
        new.writestr("mimetype",payload.pop("mimetype"),compress_type=ZIP_STORED)
        for n,bits in payload.items(): new.writestr(n,bits)
    with ZipFile(origin) as old,ZipFile(out) as new:
        assert not new.testzip()
        assert {k for k in old.namelist() if old.read(k)!=new.read(k)}=={files["Piedras"],files["Contacto piedras"],"mergedimage.png","Thumbnails/thumbnail.png"}
    return prev,a,b,c

def compare(ref,*ims):
    out=Image.new("RGB",(1510,660),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((24,16),"Piedra del fondo · forma, luz, grano y apoyo",font=ff(31),fill="#322a22")
    for x,label,im,zone in ((24,"Original · referencia",ref,(100,142,540,435)),
                            (522,"Nuestro montaje · antes",ims[0],(68,109,365,301)),
                            (1020,"Piedra posterior revisada",ims[3],(68,109,365,301))):
        d.text((x,73),label,font=ff(21),fill="#3e342a")
        small=im.convert("RGB");small.thumbnail((463,242));out.paste(small,(x,106))
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((455,round(455*crop.height/crop.width)),Image.Resampling.LANCZOS)
        out.paste(crop,(x,342))
    return out

def detail(ref,*ims):
    out=Image.new("RGB",(1590,480),"#f3efe6")
    d=ImageDraw.Draw(out)
    ff=lambda k:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",k)
    d.text((24,16),"Piedra del fondo · separar cada intervención",font=ff(31),fill="#322a22")
    for i,(label,im) in enumerate(zip(("Original","Antes","Forma y valores","+ Grano","+ Apoyo"),(ref,)+ims)):
        x=24+i*314;d.text((x,80),label,font=ff(21),fill="#3e342a")
        zone=(100,142,540,435) if i==0 else (68,109,365,301)
        crop=im.crop(zone).convert("RGB")
        crop=crop.resize((290,round(290*crop.height/crop.width)),Image.Resampling.LANCZOS)
        out.paste(crop,(x,116))
    d.text((24,370),"La luz amplia sigue la diagonal; el paso a la cara oscura se compone por valores, sin delinearla.",font=ff(17),fill="#51463b")
    d.text((24,403),"La grava y la manta quedan sin editar en esta pasada.",font=ff(17),fill="#51463b")
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("montage",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--reference",type=Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    dest=a.out/"CUENCO_MONTAJE_ESTUDIO.ora"
    if a.montage.resolve()==dest.resolve():parser.error("output must not overwrite the baseline")
    ims=steps(a.montage,dest)
    ims[-1].convert("RGB").save(a.out/"CUENCO_MONTAJE_ESTUDIO.jpg",quality=94,optimize=True)
    if a.reference:
        with Image.open(a.reference) as ref:
            compare(ref,*ims).save(a.out/"CUENCO_PIEDRA_POSTERIOR_COMPARATIVA.jpg",quality=94,optimize=True)
            detail(ref,*ims).save(a.out/"PIEDRA_POSTERIOR_ETAPAS.jpg",quality=94,optimize=True)
if __name__=="__main__":
    main()
