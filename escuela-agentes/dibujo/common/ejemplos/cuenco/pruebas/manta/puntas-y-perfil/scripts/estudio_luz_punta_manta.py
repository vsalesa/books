#!/usr/bin/env python3
"""Compare a uniform highlight with one tapering toward a fold's peak.
Reference pixels are read only for the separate review sheet."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont

def modulate(cloth,tapered):
 a=np.asarray(cloth).copy();h,w=a.shape[:2]
 yy,xx=np.ogrid[:h,:w]
 t=np.clip((yy-99)/117.,0.,1.)
 def smooth(z):
  k=np.clip(z,0.,1.);return k*k*(3-2*k)
 axis=555-36*t-6*np.sin(np.pi*t)
 env=smooth((yy-98)/18.)*smooth((230-yy)/39.)
 region=(xx>452)&(xx<627)&(yy>96)&(yy<230)
 opacity=np.clip((a[:,:,3].astype(float)-140)/104,0,1)
 if tapered:
  width=4.8+13.8*t
  lift=(37-10.*t)*np.exp(-((xx-(axis+4.0))/width)**2)
  roll=(19-4.5*t)*np.exp(-((xx-(axis+11+10*t))/(9+22*t))**2)
  turn=(16+17*t)*np.exp(-((xx-(axis-13-17*t))/(9+22*t))**2)
  half=11.*np.exp(-((xx-(axis+26+15*t))/(11+19*t))**2)
 else:
  width=12.
  lift=30*np.exp(-((xx-(axis+4.0))/width)**2)
  roll=16*np.exp(-((xx-(axis+18))/20)**2)
  turn=25*np.exp(-((xx-(axis-24))/22)**2)
  half=11.*np.exp(-((xx-(axis+32))/20)**2)
 delta=(lift+roll-turn-half)*env*region*opacity
 out=a.copy()
 tone=a[:,:,:3].astype(float);raw=tone+delta[:,:,None]
 raw=np.where(delta[:,:,None]>0,np.maximum(tone,np.minimum(raw,240.)),raw)
 out[:,:,:3]=np.uint8(np.clip(np.round(raw),0,255))
 assert np.array_equal(a[:,:,3],out[:,:,3])
 return Image.fromarray(out)

def run(archive):
 with ZipFile(archive) as z:
  stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
  layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA")) for el in reversed(stack)]
  src=Image.open(BytesIO(z.read("mergedimage.png"))).convert("RGBA")
 main=next(i for name,i in layers if name=="Manta")
 flat=modulate(main,False);tapered=modulate(main,True)
 results=[]
 for cloth in (flat,tapered):
  work=Image.new("RGBA",src.size)
  for n,a in layers:work.alpha_composite(cloth if n=="Manta" else a)
  b,c=np.asarray(src),np.asarray(work)
  y,x=np.where(np.any(b!=c,axis=2))
  assert len(y)>1500 and x.min()>452 and x.max()<627 and y.min()>96 and y.max()<230
  d=np.abs(b[:,:,:3].astype(float)-c[:,:,:3].astype(float)).mean(2)[y,x]
  print("changed",len(x),"box",tuple(int(p) for p in (x.min(),y.min(),x.max(),y.max())),
        "95th tonal delta",float(np.percentile(d,95)))
  results.append(work)
 return (src,*results),tapered

def comparison(ref,imgs):
 o=Image.new("RGB",(1510,660),"#f3efe6")
 d=ImageDraw.Draw(o);ff=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
 d.text((24,16),"Manta · ¿llega la luz a la punta del pliegue?",font=ff(31),fill="#322a22")
 for i,(label,im) in enumerate(zip(("Original · referencia","Antes","Control · ancho fijo","Gradiente hacia la punta"),(ref,)+imgs)):
  x=24+i*373;d.text((x,78),label,font=ff(19),fill="#3e342a")
  small=im.convert("RGB");small.thumbnail((347,235));o.paste(small,(x,112))
  zone=(445,85,1100,330) if i==0 else (310,76,810,278)
  crop=im.crop(zone).convert("RGB")
  crop=crop.resize((342,round(342*crop.height/crop.width)),Image.Resampling.LANCZOS)
  o.paste(crop,(x,314))
 d.text((24,282),"Recorte superior · misma silueta y trama en las tres pruebas",font=ff(16),fill="#51463b")
 d.text((24,538),"La cara iluminada se estrecha al subir. La media tinta no debe convertirse en una raya.",font=ff(17),fill="#51463b")
 return o

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument("montage",type=Path);parser.add_argument("--out",type=Path,required=True)
 parser.add_argument("--reference",type=Path)
 a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 ims,tapered=run(a.montage)
 tapered.save(a.out/"MANTA_LUZ_PUNTA_CAPA_1320x646.png",optimize=True)
 if a.reference:
  with Image.open(a.reference) as ref:comparison(ref,ims).save(a.out/"MANTA_LUZ_PUNTA_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":main()
