#!/usr/bin/env python3
"""Local fringe comparison: bundled threads, not a row of parallel hairs."""
import argparse
import runpy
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
  breadth=rng.uniform(5.1,10.8);length=rng.uniform(21,37)
  lean=rng.uniform(-18,-5);hook=rng.uniform(-12,5)
  turn=rng.uniform(.72,1.3);phase=rng.uniform(0,2*np.pi)
  def center(t):
   return u+lean*t+hook*t*t+1.6*np.sin(4*t+phase)*t,e+length*(1.16*t-.16*t*t)
  grid=np.linspace(0,1,49)
  def coords(points):
   return [(round(ss*cx),round(ss*cy)) for cx,cy in points]
  tcore=np.linspace(0,.82,35)
  ds.line(coords([(center(t)[0]+3,center(t)[1]+4) for t in tcore]),fill=(58,48,38,int(74*fade)),width=round((breadth+1.6)*ss))
  dr.line(coords([center(t) for t in tcore]),fill=(116,106,94,int(125*fade)),width=round((breadth*.76)*ss),joint="curve")
  fibers=[]
  for k in range(rng.integers(7,13)):
   phase_k=phase+k*2.399
   reach=rng.uniform(.62,1.14);start=rng.uniform(-.135,-.012)
   radius=rng.uniform(.23,.53)*breadth
   off=rng.uniform(-.23,.23)*breadth
   spread=rng.uniform(-4.3,4.3)
   width=rng.uniform(.35,1.07)
   light=rng.uniform(183,231);shade=rng.uniform(115,167)
   def cord(t):
    angle=2*np.pi*turn*t+phase_k
    xx,yy=center(t)
    amplitude=radius*(.68+.54*np.sin(np.pi*np.clip(t,0,1)))
    xx+=off+amplitude*np.sin(angle)+spread*max(0,t-.65)*2.1
    yy+=.42*amplitude*np.cos(angle)
    return xx,yy,np.cos(angle)
   cuts=np.linspace(start,reach,45)
   for i in range(len(cuts)-1):
    t0,t1=cuts[i:i+2]
    x0,y0,z0=cord(t0);x1,y1,z1=cord(t1)
    z=(z0+z1)/2
    tone=int(shade+(light-shade)*smooth((z+.14)/1.14))
    alpha=int(fade*(.68+.32*smooth((t0+.12)/.12))*(.45+.55*smooth((reach-t1)/.18))*rng.uniform(159,242))
    fibers.append((z,[(x0,y0),(x1,y1)],tone,alpha,max(1,round(width*ss*(.53+.47*smooth((reach-t1)/.25))))))
  for z,pts,tone,alpha,stroke in sorted(fibers,key=lambda f:f[0]):
   dr.line(coords(pts),fill=(tone,min(255,tone+1),max(0,tone-4),alpha),width=stroke)
  u+=rng.uniform(6.7,11.9)
 threads=tufts.resize((w,h),Image.Resampling.LANCZOS)
 shadow=sd.resize((w,h),Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(1.7))
 out=Image.new("RGBA",(w,h))
 for name,im in layers:
  if name=="Manta":out.alpha_composite(shadow);out.alpha_composite(cloth);out.alpha_composite(threads)
  else:out.alpha_composite(im)
 yy,xx=np.where(np.any(np.asarray(b)!=np.asarray(out),2))
 assert len(xx)>1000 and xx.min()>90 and xx.max()<431 and yy.min()>415 and yy.max()<585
 print("changed",len(xx),"bounds",xx.min(),yy.min(),xx.max(),yy.max())
 return b,out,cloth,threads,shadow

def sheet(ref,b,a):
 out=Image.new("RGB",(1372,548),"#f3efe6")
 d=ImageDraw.Draw(out); font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
 d.text((16,12),"Flecos de la manta · raíces, hebras y sombra",font=font(28),fill="#322a22")
 for j,(im,label) in enumerate(zip((ref,b,a),("Original · referencia","Antes · mechones más cortos","Ensayo · hebras largas y cruzadas"))):
  x=16+j*452; d.text((x,58),label,font=font(19),fill="#3e342a")
  for y,region in [(90,(0,0,*im.size)),(352,(66,605,667,824) if j==0 else (48,442,484,600))]:
   c=im.crop(region).convert("RGB")
   out.paste(c.resize((440,round(440*c.height/c.width)),Image.Resampling.LANCZOS),(x,y))
 d.text((16,321),"Detalle del tramo delantero izquierdo · la zona no se estira",font=font(17),fill="#51463b")
 return out

if __name__=="__main__":
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
 p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
 p.add_argument("--before-script",required=True,type=Path,help="Previous revision of this script, for the middle panel.")
 q=p.parse_args();q.out.mkdir(parents=True,exist_ok=True)
 study_prev=runpy.run_path(str(q.before_script))["study"]
 _,b,*_=study_prev(q.montage)
 _,a,c,t,s=study(q.montage)
 # Regenerate all three separable layers; only the comparison is tracked by default.
 for im,name in [(c,"Manta_base_local"),(t,"Flecos"),(s,"Contacto_flecos")]:im.save(q.out/(name+".png"),optimize=True)
 with Image.open(q.reference) as r:sheet(r,b,a).save(q.out/"MANTA_FLECOS_DETALLE_COMPARATIVA.jpg",quality=95,optimize=True)
