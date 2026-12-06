#!/usr/bin/env python3
"""Bowl shading and contact ablation, independently composited."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d

def smooth(a):
    t=np.clip(a,0,1)
    return t*t*(3-2*t)

def layers(path):
    with ZipFile(path) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        return [(e.get("name"),Image.open(BytesIO(z.read(e.get("src")))).convert("RGBA")) for e in reversed(stack)]

def work(path):
    ls=layers(path)
    a=np.asarray(dict(ls)["Cuenco"])
    h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
    edge=np.max(np.where(a[:,:,3]>105,np.arange(h)[:,None],-999),axis=0)
    edge=gaussian_filter1d(edge.astype(float),2)
    d=y-edge
    flanco=31*np.exp(-((x-470-.10*(y-330))/115)**2)*smooth((y-224)/112)
    giro=16*np.exp(-((x-838)/58)**2)*smooth((y-298)/92)
    boca=(5+9*np.exp(-((x-570)/83)**2))*np.exp(-((d+4)/12)**2)*smooth((y-360)/65)
    rgba=a.copy()
    rgba[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)-(flanco+giro+boca)[:,:,None]),0,255).astype('uint8')
    rgba[a[:,:,3]==0]=a[a[:,:,3]==0]
    bowl=Image.fromarray(rgba)
    width=3+2*np.exp(-((x-766)/54)**2)
    amp=(.13+.39*np.exp(-((x-660)/54)**2)+.32*np.exp(-((x-755)/42)**2)+.21*np.exp(-((x-529)/40)**2))
    foot=smooth((x-442)/35)*smooth((855-x)/39)*smooth((y-388)/46)
    opacity=amp*foot*np.exp(-((d-2)/width)**2)*smooth((d+4)/5)
    shadow=np.zeros_like(a);shadow[:,:,:3]=[37,33,30];shadow[:,:,3]=np.uint8(np.round(255*opacity))
    sh=Image.fromarray(shadow)
    def paint(on,contact):
        out=Image.new("RGBA",(w,h))
        for name,im in ls:
            if name=="Cuenco" and contact:out.alpha_composite(sh)
            out.alpha_composite(bowl if name=="Cuenco" and on else im)
        return out
    results=paint(False,False),paint(True,False),paint(True,True)
    yy,xx=np.where(np.any(np.asarray(results[0])!=np.asarray(results[1]),2))
    yy2,xx2=np.where(np.any(np.asarray(results[1])!=np.asarray(results[2]),2))
    assert np.array_equal(a[:,:,3],rgba[:,:,3]) and len(yy2)>1200
    assert (xx2.min()>442 and xx2.max()<855 and yy2.min()>388 and yy2.max()<517)
    print("Cuerpo:",len(yy),"apoyo:",len(yy2),"caja:",xx2.min(), yy2.min(),xx2.max(), yy2.max())
    return results,bowl,sh

def sheet(ref,imgs):
    o=Image.new("RGB",(1510,700),"#f3efe6")
    d=ImageDraw.Draw(o);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Cuenco · volumen de la madera y sombra de apoyo",font=font(30),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes","Volumen · sin apoyo nuevo","Volumen + sombra de apoyo"))):
        x=20+j*372;d.text((x,63),label,font=font(17),fill="#3e342a")
        for y,region in [(94,(0,0,*im.size)),(305,(520,215,1290,690) if j==0 else (385,167,900,520)),
                         (590,(540,569,1253,698) if j==0 else (400,438,879,522))]:
            c=im.crop(region).convert("RGB")
            o.paste(c.resize((352,round(352*c.height/c.width)),Image.Resampling.LANCZOS),(x,y))
    d.text((20,272),"Cuerpo · se conserva la silueta y se oscurece el costado",font=font(17),fill="#51463b")
    d.text((20,557),"Borde de apoyo · la oscuridad no se reparte por igual",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    k=p.parse_args();k.out.mkdir(parents=True,exist_ok=True)
    imgs,bowl,shadow=work(k.montage)
    bowl.save(k.out/"CUENCO_SOMBRA_MADERA_CAPA.png",optimize=True)
    shadow.save(k.out/"CUENCO_APOYO_CAPA.png",optimize=True)
    with Image.open(k.reference) as ref:sheet(ref,imgs).save(k.out/"CUENCO_SOMBRA_APOYO_COMPARATIVA.jpg",quality=95,optimize=True)
