"""Two silhouette-only tests for the large toe. No added shading.
Run with: python estudio_eje_f1.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_DEDOS_CORRECCION_CAPA.png
The reference only appears in comparison crops, never in the candidate layer.
"""
from io import BytesIO
from pathlib import Path
import tempfile, subprocess, sys
from zipfile import ZipFile
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from shutil import copyfile
root=Path(__file__).parent
original,ora,prior=map(lambda f:Path(f).resolve(),sys.argv[1:4])
line="(902,345),(902,352),(903,357),(905,363),(912,368),(918,369.6)"
sketch=(root/'boceto_cinco_dedos.py').read_text()
assert sketch.count(line)==1
renderer=root/'aplicar_boceto_dedos.py'
with ZipFile(ora) as z: master=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
def apply(path):
    im=master.copy(); p=Image.open(path).convert('RGBA'); im.paste(p,(886,314),p);return im
base=apply(root/"PIE_F1_APOYO_CAPA.png")
variants=[
 ("4 ALARGAR EL EJE VISIBLE","(901,345),(899.5,351),(900.6,358),(903.0,369),(912.4,379),(918,369.6)"),
 ("5 FLEXION ASIMETRICA","(901,345),(899.5,351),(900.6,358),(903.8,369),(907.0,377),(918,369.6)"),
]
r=Image.open(original).convert('RGB'); sx,sy=r.width/base.width,r.height/base.height
c0,c1=complex(879,383),complex(1290,330); r0,r1=complex(882*sx,387*sy),complex(1277*sx,344*sy)
z=(r1-r0)/(c1-c0);off=r0-z*c0+z*complex(3,-4)
ref=r.transform(base.size,Image.Transform.AFFINE,(z.real,-z.imag,off.real,z.imag,z.real,off.imag),resample=Image.Resampling.BICUBIC)
out=[]
for i,(label,v) in enumerate(variants,1):
    with tempfile.TemporaryDirectory() as td:
        d=Path(td)
        (d/'boceto_cinco_dedos.py').write_text(sketch.replace(line,v))
        copyfile(renderer,d/renderer.name)
        subprocess.run([sys.executable,str(d/renderer.name),str(original),str(ora),str(prior)],cwd=d,check=True)
        layer=d/'PIE_DEDOS_CORRECCION_CAPA.png'; im=apply(layer)
        b=np.asarray(im); a=np.asarray(base)
        y,x=np.where(np.any(a!=b,axis=2))
        assert len(y)>0 and x.min()>=895 and x.max()<=926 and y.min()>=335 and y.max()<=379
        assert np.array_equal(a[333:350,909:932],b[333:350,909:932]),"nail anchors unchanged"
        out.append((label,im,len(x)))
        print(i,len(x),(x.min(),x.max(),y.min(),y.max()))
crop=(887,328,944,381)
quad=Image.new('RGB',(1008,639),'#f4ede3'); d=ImageDraw.Draw(quad)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im): return im.crop(crop).resize((234,218),Image.Resampling.LANCZOS)
for i,(label,im,num) in enumerate([('ORIGINAL',ref,0),('BOCETO ANTERIOR',base,0)]+out):
    x=9+i*251
    d.text((x,8),label,font=font,fill='#38291f')
    quad.paste(detail(im),(x,31))
    if i:
        d.text((x,257),"ORIGINAL ENCIMA · 50 %",font=font,fill='#38291f')
        quad.paste(Image.blend(detail(im),detail(ref),.5),(x,280))
    d.text((x,505),"ESCENA · MISMA ESCALA",font=font,fill='#38291f')
    whole=(r if i==0 else im).copy(); whole.thumbnail((234,114),Image.Resampling.LANCZOS)
    quad.paste(whole,(x,525+(114-whole.height)//2))
quad=quad.crop((0,0,1008,639));quad.save(root/'PIE_F1_EJE_COTEJO_INTERNO.jpg',quality=89,optimize=True)
panel=Image.new("RGB",(1220,510),"#f4ede3"); d=ImageDraw.Draw(panel)
for i,im in enumerate([ref,apply(root/'PIE_F1_APOYO_CAPA.png')]):
    x0=9+i*610;y0=28
    panel.paste(im.crop((870,300,1070,447)).resize((600,441),Image.Resampling.LANCZOS),(x0,y0))
    for x in range(880,1070,10):
        xx=x0+3*(x-870);d.line((xx,y0,xx,y0+441),fill='#a58c77',width=1);d.text((xx,y0+443),str(x),fill='black')
    for y in range(310,447,10):
        yy=y0+3*(y-300);d.line((x0,yy,x0+600,yy),fill='#a58c77',width=1);d.text((x0,yy),str(y),fill='black')
    d.text((x0,4),"REFERENCE APPROX." if not i else "CANDIDATE",fill="black")
panel.save("PIE_F1_EJE_CONTEXTO.jpg",quality=90)
