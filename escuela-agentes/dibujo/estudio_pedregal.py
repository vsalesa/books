#!/usr/bin/env python3
"""Gravel sorted by scale and location, then its shadows, from our own cloth montage."""
import argparse, math
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_STORED
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont

def png(im):
 b=BytesIO();im.save(b,format="PNG");return b.getvalue()

def pebbles(mat):
 w,h=mat.size
 a=np.asarray(mat.getchannel("A"))
 rng=np.random.default_rng(11690)
 packs=[(1195,509,44,55,75),(1233,570,58,43,89),(1060,598,104,26,52),(749,608,130,23,48),
        (346,588,117,43,51),(135,545,87,40,58),(112,247,51,63,38),
        (385,118,154,42,45),(727,81,172,40,46),(1107,140,126,56,39)]
 pts=[]
 def admiss(x,y,pad=0):
  if x<35+pad or x>w-27-pad or y<35+pad or y>h-19-pad:return False
  if a[round(y),round(x)]>=75:return False
  return not (x>1150 and y<305 and y>147)
 for cx,cy,sx,sy,n in packs:
  for i in range(n):
   x=float(rng.normal(cx,sx));y=float(rng.normal(cy,sy))
   if not admiss(x,y):continue
   depth=.45+.95*np.clip((y-53)/h,0,1)
   scale=float((rng.uniform(.65,2.1) if i%7 else rng.uniform(2.5,4.9))*depth)
   pts.append((x,y,scale,False))
 for x,y,r in [(1216,442,5.3),(1258,446,6.1),(1228,494,8.4),(1195,522,6.1),(1248,549,8.4),(1280,569,5.4),
           (1086,568,5.2),(1125,577,7.8),(1013,591,5.7),(837,599,5.4),(752,615,4.7),
           (411,591,6.5),(331,567,4.3),(241,542,4.0),(117,490,5.4),(81,459,5.5),
           (97,282,3.8),(119,295,4.9),(294,120,4.5),(337,105,4.4),(400,117,2.9),(666,75,3.2),(963,125,2.9)]:
  if admiss(x,y,5):pts.append((x,y,r,True))
 size=(w*2,h*2)
 body=Image.new("RGBA",size); p=ImageDraw.Draw(body)
 dust=Image.new("RGBA",size); dp=ImageDraw.Draw(dust)
 for cx,cy,sx,sy,_ in packs:
  for i in range(18):
   x=float(rng.normal(cx,sx*.54));y=float(rng.normal(cy,sy*.54))
   if not admiss(x,y):continue
   r=float(rng.uniform(3.0,12.0)); v=int(rng.uniform(104,158))
   dp.ellipse((2*(x-r),2*(y-r*.45),2*(x+r),2*(y+r*.45)),fill=(v+4,v,v-4,int(rng.uniform(6,23))))
 body.alpha_composite(dust.filter(ImageFilter.GaussianBlur(5.1)))
 for cx,cy,sx,sy,_ in packs:
  for i in range(260):
   x=float(rng.normal(cx,sx*.72)); y=float(rng.normal(cy,sy*.71))
   if not admiss(x,y):continue
   gray=int(rng.uniform(146,218)); opacity=int(rng.uniform(24,60))
   dx=float(rng.uniform(.25,1.35));dy=float(rng.uniform(-.48,.55))
   p.line((round(x*2),round(y*2),round((x+dx)*2),round((y+dy)*2)),fill=(gray+3,gray,gray-4,opacity),width=1)
 shadow=Image.new("L",size); q=ImageDraw.Draw(shadow)
 tight=Image.new("L",size); ct=ImageDraw.Draw(tight)
 def xy(ps):return [(round(x*2),round(y*2)) for x,y in ps]
 for x,y,r,anchor in sorted(pts,key=lambda f:f[1]):
  rot=float(rng.uniform(-.51,.51)); cr,sr=math.cos(rot),math.sin(rot)
  s=float(rng.uniform(.43,.75))
  def point(u,v):
   return x+r*(u*cr-v*sr*s),y+r*(u*sr+v*cr*s)
  polygon=[point(*uv) for uv in [(-.98,.02),(-.58,-.57),(-.1,-.82),(.61,-.58),(1.,-.01),(.65,.66),(-.43,.72)]]
  v=int(rng.uniform(151,207) if anchor else rng.uniform(157,214))
  opacity=int(rng.uniform(160,226) if anchor else rng.uniform(75,179))
  p.polygon(xy(polygon),fill=(v+3,v,v-4,opacity))
  pv=min(v+22,239)
  top=[polygon[k] for k in (0,1,2,3,4)]+[point(.31,.14),point(-.43,.25)]
  p.polygon(xy(top),fill=(pv+2,pv,pv-5,opacity))
  v0=max(v-23,50)
  dark=[point(-.43,.25),point(.31,.14),polygon[4],polygon[5],polygon[6]]
  p.polygon(xy(dark),fill=(v0+3,v0,v0-4,opacity))
  if anchor:
   p.line(xy([polygon[1],polygon[2],point(.34,-.53)]),fill=(220,215,207,135),width=1)
   for k in range(10):
    xx,yy=point(float(rng.uniform(-.43,.53)),float(rng.uniform(-.42,.4)))
    t=int(rng.uniform(140,224)); p.point(xy([(xx,yy)]),fill=(t+3,t,t-4,148))
  if r>.93:
   offset=r*.30; fall=r*.36
   q.ellipse((round((x-r*1.04-offset)*2),round((y-r*.44+fall)*2),round((x+r*.86-offset)*2),round((y+r*.55+fall)*2)),fill=int(min(92,9+r*8.6)))
   ct.ellipse((round((x-r*.62)*2),round((y+r*.29)*2),round((x+r*.34)*2),round((y+r*.66)*2)),fill=int(min(123,14+r*13.0)))
 shade=Image.new("RGBA",(w,h),(64,56,49));shade.putalpha(shadow.filter(ImageFilter.GaussianBlur(1.6)).resize((w,h),Image.Resampling.LANCZOS))
 near=Image.new('RGBA',(w,h),(47,42,37));near.putalpha(tight.filter(ImageFilter.GaussianBlur(.70)).resize((w,h),Image.Resampling.LANCZOS));shade.alpha_composite(near)
 return body.resize((w,h),Image.Resampling.LANCZOS),shade,len(pts)

def render(origin,dest):
 with ZipFile(origin) as old:data={n:old.read(n) for n in old.namelist()}
 tree=ET.fromstring(data["stack.xml"]);stack=tree.find("stack")
 mat_node=next(el for el in stack if el.get("name")=="Manta")
 ground=next(el for el in stack if el.get("name")=="Camino")
 mat=Image.open(BytesIO(data[mat_node.get("src")])).convert("RGBA")
 old=Image.open(BytesIO(data["mergedimage.png"])).convert("RGBA")
 body,shade,count=pebbles(mat)
 def mix(peb=None,sh=None):
  out=Image.new("RGBA",mat.size)
  for n in reversed(list(stack)):
   out.alpha_composite(Image.open(BytesIO(data[n.get("src")])).convert("RGBA"))
   if n is ground:
    if sh is not None:out.alpha_composite(sh)
    if peb is not None:out.alpha_composite(peb)
  return out
 assert np.array_equal(np.asarray(mix()),np.asarray(old))
 ims=(old,mix(body),mix(body,shade))
 print("grains and pebbles",count)
 for a,b in zip(ims,ims[1:]):
  ys,xs=np.where(np.any(np.asarray(a)!=np.asarray(b),axis=2))
  assert len(xs)>1200
  print(len(xs),tuple(int(k) for k in (xs.min(),ys.min(),xs.max(),ys.max())))
 for k,name,im in [("pedregal","Guijarros y gravilla",body),("pedregal-sombras","Sombras de la gravilla",shade)]:
  path=f"data/{k}.png";data[path]=png(im)
  stack.insert(list(stack).index(ground),ET.Element("layer",name=name,src=path,x="0",y="0",opacity="1.0",visibility="visible",**{"composite-op":"svg:src-over"}))
 data["stack.xml"]=ET.tostring(tree,encoding="utf-8")
 data["mergedimage.png"]=png(ims[-1]);thumb=ims[-1].copy();thumb.thumbnail((256,256));data["Thumbnails/thumbnail.png"]=png(thumb)
 with ZipFile(dest,"w") as new:
  new.writestr("mimetype",data.pop("mimetype"),compress_type=ZIP_STORED)
  for n,v in data.items():new.writestr(n,v)
 with ZipFile(origin) as old_z,ZipFile(dest) as new:
  assert not new.testzip()
  assert {k for k in old_z.namelist() if old_z.read(k)!=new.read(k)}=={"stack.xml","mergedimage.png","Thumbnails/thumbnail.png"}
 return ims

def compare(ref,ims):
 o=Image.new("RGB",(1510,660),"#f3efe6")
 d=ImageDraw.Draw(o);ff=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
 d.text((24,16),"Pedregal · guijarros, huecos y sombra de contacto",font=ff(31),fill="#322a22")
 for i,(label,im) in enumerate(zip(("Original · referencia","Antes","+ Pedregal","+ Sombras"),(ref,)+ims)):
  x=24+i*373;d.text((x,78),label,font=ff(19),fill="#3e342a")
  small=im.convert("RGB");small.thumbnail((347,235));o.paste(small,(x,112))
  zone=(1360,575,1815,837) if i==0 else (1027,421,1317,625)
  crop=im.crop(zone).convert("RGB")
  crop=crop.resize((342,round(342*crop.height/crop.width)),Image.Resampling.LANCZOS)
  o.paste(crop,(x,307))
 d.text((24,282),"Borde derecho · escala y apoyo de la gravilla",font=ff(16),fill="#51463b")
 d.text((24,595),"Agrupaciones irregulares; la sombra de las piedras del suelo no se mezcla con la de la manta.",font=ff(16),fill="#51463b")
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
  with Image.open(a.reference) as ref:compare(ref,ims).save(a.out/"PEDREGAL_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":main()
