#!/usr/bin/env python3
"""Make weave follow the approved-for-study folds, then break the fringe into groups."""
import argparse, math
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_STORED
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont

def png(im):
 b=BytesIO();im.save(b,format="PNG");return b.getvalue()

def weave(im):
 b=np.asarray(im).copy()
 h,w=b.shape[:2]; yy,xx=np.ogrid[:h,:w]
 rng=np.random.default_rng(43392)
 # Use the same coordinates as the form pass so the weave compresses into its valley.
 yc=440.-.117*(xx-940)+16.*np.exp(-((xx-1050)/69.)**2)
 v=yy-yc
 warp=yy+8*np.exp(-(v/15.)**2)-2*np.exp(-((v-28)/15.)**2)+4*np.sin(xx/98.+yy/136.)
 fine=rng.normal(0,1.05,(h,w))
 local=Image.fromarray(rng.integers(30,220,(90,140),dtype=np.uint8)).resize((w,h),Image.Resampling.BICUBIC)
 variation=(np.asarray(local).astype(float)-126.)/95.
 a=(.92*xx+.31*warp+.82*variation)/4.5
 c=(-.50*xx+.86*warp+1.15*variation)/3.35
 pa=np.sin(2*np.pi*a);pc=np.sin(2*np.pi*c)
 crossover=np.sin(np.pi*a)*np.sin(np.pi*c)
 chain=np.where(crossover>0,pa,pc)*7.3+(pa+pc)*2.5
 # Broad variance and a few irregular stitches keep the alternation from becoming a grid.
 fiber=Image.new("L",(w,h),128);p=ImageDraw.Draw(fiber)
 mask=np.clip((b[:,:,3].astype(float)-70)/165.,0,1)
 for i in range(6100):
  x=int(rng.integers(80,1240));y=int(rng.integers(155,590))
  if mask[y,x]<.88 or rng.random()>.74:continue
  t=((440-.117*(x-940)+16*math.exp(-((x-1050)/69)**2))-y)/17
  direction=(.5 if i%3 else -.96)+.25*math.tanh(t)
  r=float(rng.uniform(1.7,5.9))*(.8+.2*abs(math.tanh(t)))
  p.line((x,y,x+r*math.cos(direction),y+r*math.sin(direction)), fill=round(128+rng.uniform(-25,22)),width=1)
 inherited=np.asarray(im.filter(ImageFilter.GaussianBlur(1.25)))[:,:,:3].astype(float)
 old=b[:,:,:3].astype(float)
 crest=np.exp(-((v+10)/8.7)**2)*np.clip((xx-828)/208.,0,1)
 trough=np.exp(-((v-8)/9.)**2)*np.clip((xx-833)/188.,0,1)
 # Tonal response is tied to the same curved plane; secondary highlights are not uniform.
 density=1.17+.24*crest-.23*trough
 relative=8.5*crest-10.0*trough
 delta=mask*(chain*(.7+.3*variation)*density +(np.asarray(fiber).astype(float)-128.)*.58+fine+relative)
 b[:,:,:3]=np.uint8(np.clip(np.rint(old+((inherited-old)*mask[:,:,None]*.32)+delta[:,:,None]),0,255))
 assert np.array_equal(b[:,:,3],np.asarray(im)[:,:,3])
 return Image.fromarray(b)

def fringe(manta):
 w,h=manta.size
 val=np.asarray(manta.getchannel("A"))
 rng=np.random.default_rng(56241)
 ink=Image.new("RGBA",(w*2,h*2));pen=ImageDraw.Draw(ink)
 sh=Image.new("L",(w,h)); sd=ImageDraw.Draw(sh)
 def knot(x,y,dx,dy):
  if rng.random()<.17:return
  count=int(rng.integers(5,12)); base=float(rng.uniform(10.0,23.5))
  for k in range(count):
   s=float(rng.uniform(-3.8,3.8)); e=base*float(rng.uniform(.54,1.18))
   tx=s*dy;ty=-s*dx
   x0,y0=x+tx,y+ty
   x1,y1=x0+dx*e*.47+rng.uniform(-2.2,2.2),y0+dy*e*.53
   x2,y2=x0+dx*e+rng.uniform(-5.3,5.3),y0+dy*e+rng.uniform(-2,2)
   tone=int(rng.uniform(86,220))
   pen.line([(int(2*x0),int(2*y0)),(int(2*x1),int(2*y1)),(int(2*x2),int(2*y2))],
            fill=(tone+3,tone,tone-4,int(rng.uniform(119,208))),width=int(rng.integers(1,5)),joint="curve")
   if k%3==0:sd.line((x1-2,y1+2,x2-1,y2+3),fill=int(rng.uniform(30,71)),width=2)
 # Short right-edge groups emerge only where the folded edge is visible.
 y=424
 while y<505:
  xhit=np.flatnonzero(val[y,1010:1270]>180)
  if xhit.size:knot(int(xhit[-1]+1008),y,.86,.51)
  y+=int(rng.integers(7,14))
 # A run of front fringe is deliberately interrupted by gaps, not a row of teeth.
 x=159
 while x<615:
  yhit=np.flatnonzero(val[315:640,x]>191)
  if yhit.size:knot(x,int(yhit[-1]+312),-.23,.97)
  x+=int(rng.integers(10,21))
 fib=ink.resize((w,h),Image.Resampling.LANCZOS)
 shade=Image.new("RGBA",(w,h),(64,56,48));shade.putalpha(sh.filter(ImageFilter.GaussianBlur(1.55)))
 return fib,shade

def render(origin,dest):
 with ZipFile(origin) as old: data={n:old.read(n) for n in old.namelist()}
 tree=ET.fromstring(data["stack.xml"]);stack=tree.find("stack")
 node=next(el for el in stack if el.get("name")=="Manta")
 name=node.get("src")
 base=Image.open(BytesIO(data[name])).convert("RGBA")
 old=Image.open(BytesIO(data["mergedimage.png"])).convert("RGBA")
 woven=weave(base);fib,shade=fringe(woven)
 filled=Image.alpha_composite(woven,fib)
 def mix(mat,sh=None):
  out=Image.new("RGBA",base.size)
  for l in reversed(list(stack)):
   if l is node:
    if sh is not None:out.alpha_composite(sh)
    out.alpha_composite(mat)
   else:out.alpha_composite(Image.open(BytesIO(data[l.get("src")])).convert("RGBA"))
  return out
 assert np.array_equal(np.asarray(mix(base)),np.asarray(old))
 stages=(old,mix(woven),mix(filled,shade))
 for a,b in zip(stages,stages[1:]):
  ys,xs=np.where(np.any(np.asarray(a)!=np.asarray(b),axis=2))
  assert len(xs)>1200
  print(len(xs),tuple(int(k) for k in (xs.min(),ys.min(),xs.max(),ys.max())))
 data[name]=png(filled)
 path="data/manta-flecos-sombra.png"
 data[path]=png(shade)
 stack.insert(list(stack).index(node)+1,ET.Element("layer",name="Sombras de mechones",src=path,x="0",y="0",opacity="1.0",visibility="visible",**{"composite-op":"svg:src-over"}))
 data["stack.xml"]=ET.tostring(tree,encoding="utf-8")
 data["mergedimage.png"]=png(stages[-1])
 thumb=stages[-1].copy();thumb.thumbnail((256,256));data["Thumbnails/thumbnail.png"]=png(thumb)
 with ZipFile(dest,"w") as new:
  new.writestr("mimetype",data.pop("mimetype"),compress_type=ZIP_STORED)
  for n,bits in data.items():new.writestr(n,bits)
 with ZipFile(origin) as old_z,ZipFile(dest) as new:
  assert not new.testzip()
  assert {k for k in old_z.namelist() if old_z.read(k)!=new.read(k)}=={name,"stack.xml","mergedimage.png","Thumbnails/thumbnail.png"}
 return stages

def compare(ref,ims):
 o=Image.new("RGB",(1510,780),"#f3efe6")
 d=ImageDraw.Draw(o);ff=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
 d.text((24,16),"La manta: tejido que gira y flecos agrupados",font=ff(31),fill="#322a22")
 for i,(label,im) in enumerate(zip(("Original · referencia","Antes","+ Trama","+ Flecos"),(ref,)+ims)):
  x=24+i*373;d.text((x,78),label,font=ff(19),fill="#3e342a")
  small=im.convert("RGB");small.thumbnail((347,235));o.paste(small,(x,112))
  for k,zone in enumerate((((1080,505,1740,831),(24,548,644,817)) if i==0 else ((774,374,1305,626),(46,378,524,624)))):
   crop=im.crop(zone).convert("RGB")
   crop=crop.resize((342,round(342*crop.height/crop.width)),Image.Resampling.LANCZOS)
   o.paste(crop,(x,306+218*k))
 d.text((24,282),"Zona bajo la suela · el hilo y el grano responden a la cresta y al valle",font=ff(16),fill="#51463b")
 d.text((24,501),"Borde delantero · comprobar grupos, huecos y contacto, no una fila regular",font=ff(16),fill="#51463b")
 d.text((24,753),"No se mueve ni se repinta el pie, las piedras, el cuenco ni el cordel.",font=ff(16),fill="#51463b")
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
  with Image.open(a.reference) as ref:compare(ref,ims).save(a.out/"MANTA_TRAMA_Y_FLECOS_COMPARATIVA.jpg",quality=94,optimize=True)
if __name__=="__main__":main()
