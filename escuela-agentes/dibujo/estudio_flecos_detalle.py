#!/usr/bin/env python3
"""Local fringe comparison: bundled threads, not a row of parallel hairs."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from scipy.ndimage import gaussian_filter1d
from PIL import Image,ImageDraw,ImageFont,ImageFilter

def smooth(a):
 t=np.clip(a,0,1);return t*t*(3-2*t)

def study(path):
 with ZipFile(path) as z:
  layers=[(e.get("name"),Image.open(BytesIO(z.read(e.get("src")))).convert("RGBA"))
          for e in reversed(list(ET.fromstring(z.read("stack.xml")).find("stack")))]
  b=Image.open(BytesIO(z.read("mergedimage.png"))).convert("RGBA")
 old=dict(layers)["Manta"];a=np.asarray(old).copy();h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
 edge=gaussian_filter1d(np.max(np.where(a[:,:,3]>165,np.arange(h)[:,None],0),axis=0).astype(float),3)
 taper=smooth((x-103)/34)*smooth((426-x)/35)
 clear=taper*smooth((y-edge-1)/5)
 a[:,:,3]=np.uint8(np.round(a[:,:,3]*(1-.86*clear)))
 cloth=Image.fromarray(a)
 rng=np.random.default_rng(28075);ss=3
 tufts=Image.new("RGBA",(w*ss,h*ss));sd=Image.new("RGBA",tufts.size)
 dr,ds=ImageDraw.Draw(tufts),ImageDraw.Draw(sd)
 u=116.
 while u<414:
  e=float(edge[round(u)])-rng.uniform(1,3)
  fade=float(smooth((u-103)/27)*smooth((426-u)/28))
  breadth=rng.uniform(4.0,8.5);length=rng.uniform(11,24)
  lean=rng.uniform(-9,-2);hook=rng.uniform(-15,-4)
  def path(d0,dl,dl2=0,dy=0):
   return [(round(ss*(u+d0*(1-.39*t)+lean*t+hook*t*t+dl2*np.sin(np.pi*t))),
            round(ss*(e+dy+(1.25*t-.25*t*t)*dl))) for t in np.linspace(0,1,16)]
  ds.line(path(1,length*.99,1,4),fill=(43,36,32,int(65*fade)),width=round((breadth+1.5)*ss))
  dr.line(path(0,length*.77,2,-1),fill=(112,103,92,int(122*fade)),width=round(breadth*ss),joint="curve")
  for k in range(rng.integers(8,14)):
   position=(k/11-.5)*breadth+rng.uniform(-1.1,1.1)
   tone=int(rng.uniform(132,218))
   dr.line(path(position,length*rng.uniform(.55,1.16),rng.uniform(-2.8,2.8),rng.uniform(-3.2,0.8)),
           fill=(tone,min(255,tone+1),max(0,tone-4),int(rng.uniform(155,246)*fade)),
           width=max(1,round(rng.uniform(.37,1.18)*ss)),joint="curve")
  u+=rng.uniform(5.5,10.4)
 threads=tufts.resize((w,h),Image.Resampling.LANCZOS)
 shadow=sd.resize((w,h),Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(1.7))
 out=Image.new("RGBA",(w,h))
 for name,im in layers:
  if name=="Manta":out.alpha_composite(shadow);out.alpha_composite(cloth);out.alpha_composite(threads)
  else:out.alpha_composite(im)
 yy,xx=np.where(np.any(np.asarray(b)!=np.asarray(out),2))
 assert len(xx)>1000 and xx.min()>90 and xx.max()<431 and yy.min()>415 and yy.max()<570
 print("changed",len(xx),"bounds",xx.min(),yy.min(),xx.max(),yy.max())
 return b,out,cloth,threads,shadow

def sheet(ref,b,a):
 out=Image.new("RGB",(1372,548),"#f3efe6")
 d=ImageDraw.Draw(out); font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
 d.text((16,12),"Flecos de la manta · raíces, hebras y sombra",font=font(28),fill="#322a22")
 for j,(im,label) in enumerate(zip((ref,b,a),("Original · referencia","Antes · flecos muy finos","Ensayo · grupos de hebras"))):
  x=16+j*452; d.text((x,58),label,font=font(19),fill="#3e342a")
  for y,region in [(90,(0,0,*im.size)),(352,(66,605,667,824) if j==0 else (48,442,484,600))]:
   c=im.crop(region).convert("RGB")
   out.paste(c.resize((440,round(440*c.height/c.width)),Image.Resampling.LANCZOS),(x,y))
 d.text((16,321),"Detalle del tramo delantero izquierdo · la zona no se estira",font=font(17),fill="#51463b")
 return out

if __name__=="__main__":
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
 p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
 q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
 b,a,c,t,s=study(q.montage)
 # Regenerate all three separable layers; only the comparison is tracked by default.
 for im,name in [(c,"Manta_base_local"),(t,"Flecos"),(s,"Contacto_flecos")]:im.save(q.out/(name+".png"),optimize=True)
 with Image.open(q.reference) as r:sheet(r,b,a).save(q.out/"MANTA_FLECOS_DETALLE_COMPARATIVA.jpg",quality=95,optimize=True)
