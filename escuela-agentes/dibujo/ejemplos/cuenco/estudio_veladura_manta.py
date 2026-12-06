#!/usr/bin/env python3
"""Local tonal-glaze study. It does not simulate pigment or read visual references to draw."""
import argparse
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_STORED
import numpy as np
from PIL import Image,ImageDraw,ImageFont

def png(im):
 b=BytesIO();im.save(b,format="PNG");return b.getvalue()

def overlays(mat):
 alpha=np.asarray(mat.getchannel("A"))
 h,w=alpha.shape
 yy,xx=np.ogrid[:h,:w]
 mask=np.clip((alpha.astype(float)-120)/115,0,1)
 patch=(xx>927)&(xx<1221)&(yy>397)&(yy<525)
 def g(cx,cy,rx,ry):
  return np.exp(-((xx-cx)/rx)**2-((yy-cy)/ry)**2)
 def taper(x,a,b):
  t=np.clip((x-a)/(b-a),0,1)
  return t*t*(3-2*t)
 edge=taper(xx,927,985)*taper(xx,1221,1157)*taper(yy,397,428)*taper(yy,525,497)
 # Reserve the original crest. A broad veil traces the valley,
 # not the bright facing plane. Two unequal localized veils support its turn.
 crest=440.-.117*(xx-940)+16.*np.exp(-((xx-1050)/69.)**2)
 reserve=1.-.91*np.exp(-((yy-(crest-11.))/10.)**2)
 wide=g(1096,468,113,35)*(.65+.35*np.sin((xx-939)/110.)**2)
 first=.27*wide*edge*reserve*mask*patch
 valley=crest+10.+3.*np.sin((xx-1010.)/31.)
 fine=(.15*g(1076,448,92,34)+.11*g(1140,425,57,23))*np.exp(-((yy-valley)/(9.4+2*np.sin((xx-965.)/62.)))**2)*edge*reserve*mask*patch
 def tint(op,color):
  layer=Image.new("RGBA",mat.size,color)
  layer.putalpha(Image.fromarray(np.uint8(np.rint(op*255))))
  return layer
 a=tint(first,(96,88,81))
 b=tint(fine,(101,94,88))
 return a,b

def render(origin,dest):
 with ZipFile(origin) as old:data={n:old.read(n) for n in old.namelist()}
 tree=ET.fromstring(data["stack.xml"]);stack=tree.find("stack")
 node=next(el for el in stack if el.get("name")=="Manta")
 name=node.get("src")
 mat=Image.open(BytesIO(data[name])).convert("RGBA")
 old=Image.open(BytesIO(data["mergedimage.png"])).convert("RGBA")
 ga,gb=overlays(mat)
 def mix(aa=()):
  out=Image.new("RGBA",mat.size)
  for layer in reversed(list(stack)):
   out.alpha_composite(Image.open(BytesIO(data[layer.get("src")])).convert("RGBA"))
   if layer is node:
    for m in aa:out.alpha_composite(m)
  return out
 assert np.array_equal(np.asarray(mix()),np.asarray(old))
 ims=(old,mix((ga,)),mix((ga,gb)))
 for b,c in zip(ims,ims[1:]):
  p,q=np.asarray(b),np.asarray(c)
  ys,xs=np.where(np.any(p!=q,axis=2))
  box=tuple(int(k) for k in (xs.min(),ys.min(),xs.max(),ys.max()))
  assert xs.size>1000 and box[0]>927 and box[2]<1221 and box[1]>397 and box[3]<525
  d=np.abs(p[:,:,:3].astype(float)-q[:,:,:3].astype(float)).mean(2)[ys,xs]
  print("pixels",len(xs),"box",box,"95th",float(np.percentile(d,95)))
 for f,n,layer in (("veladura-amplia","Veladura de manta, valle amplio",ga),("veladura-selectiva","Veladura de manta, giro local",gb)):
  path=f"data/{f}.png"
  data[path]=png(layer)
  stack.insert(list(stack).index(node),ET.Element("layer",name=n,src=path,x="0",y="0",opacity="1.0",visibility="visible",**{"composite-op":"svg:src-over"}))
 data["stack.xml"]=ET.tostring(tree,encoding="utf-8")
 data["mergedimage.png"]=png(ims[-1]);thumb=ims[-1].copy();thumb.thumbnail((256,256));data["Thumbnails/thumbnail.png"]=png(thumb)
 with ZipFile(dest,"w") as new:
  new.writestr("mimetype",data.pop("mimetype"),compress_type=ZIP_STORED)
  for n,bits in data.items():new.writestr(n,bits)
 with ZipFile(origin) as oldz,ZipFile(dest) as new:
  assert not new.testzip()
  assert {k for k in oldz.namelist() if oldz.read(k)!=new.read(k)}=={"stack.xml","mergedimage.png","Thumbnails/thumbnail.png"}
 return ims

def compare(ref,ims):
 o=Image.new("RGB",(1510,660),"#f3efe6")
 d=ImageDraw.Draw(o);ff=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
 d.text((24,16),"Manta · probar una veladura sin tapar la trama",font=ff(31),fill="#322a22")
 for i,(label,im) in enumerate(zip(("Original · referencia","Antes","Veladura amplia","+ Veladura selectiva"),(ref,)+ims)):
  x=24+i*373;d.text((x,78),label,font=ff(19),fill="#3e342a")
  small=im.convert("RGB");small.thumbnail((347,235));o.paste(small,(x,112))
  zone=(1080,505,1740,831) if i==0 else (822,365,1269,550)
  crop=im.crop(zone).convert("RGB")
  crop=crop.resize((342,round(342*crop.height/crop.width)),Image.Resampling.LANCZOS)
  o.paste(crop,(x,309))
 d.text((24,280),"Recortes de revisión: el claro de la cresta ya estaba reservado",font=ff(16),fill="#51463b")
 d.text((24,585),"Solo se modifica el tono en un recorte. Forma, textura, suelo y piezas permanecen fijos.",font=ff(16),fill="#51463b")
 return o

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
  with Image.open(a.reference) as ref:compare(ref,ims).save(a.out/"MANTA_VELADURA_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":main()
