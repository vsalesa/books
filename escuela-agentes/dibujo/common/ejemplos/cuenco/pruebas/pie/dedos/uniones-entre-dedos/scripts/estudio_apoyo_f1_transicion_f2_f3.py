"""Paint study: cast contact on the insole versus the plane change between F2 and F3."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont

s=Path(sys.argv[1]).resolve(); source=Path(sys.argv[2]); prev=Path(__file__).with_name('estudio_f1_f2_contactos.py')
argv=sys.argv
try:
    sys.argv=list(map(str,[prev,s,source]))
    gg={}; src=prev.read_text()
    exec(compile(src[:src.index('\nbest=int')],str(prev),'exec'),gg)
finally:
    sys.argv=argv
ref,base,plane,leather=[gg[k] for k in ('ref','base','plane','leather')]
rgb=np.asarray(base,dtype=float)
X,Y=np.meshgrid(np.arange(876,1310),np.arange(175,434))
# The conservative insole guard starts below the skin in the study, not
# at the location of the corresponding edge in the original.
top=np.interp(X,[1004,1012,1021,1030,1040,1051],[390,392,392,391,390,390])
guard=(Y>=top)&(Y<=399)&(X>=1004)&(X<=1051)&(leather==0)
shadow=plane([(1005,389),(1013,390),(1024,390),(1036,389),(1045,387),(1049,388),(1047,392),(1038,394),(1026,395),(1015,394),(1007,392)],1.35,guard)
broad=plane([(1004,389),(1014,390),(1025,391),(1036,389),(1046,388),(1050,390),(1047,394),(1038,396),(1024,398),(1011,396),(1006,393)],2.0,guard)
# Only broad reflected values in F2/F3; no new crease, edge or grain.
f23=(X>=948)&(X<=1003)&(Y>=365)&(Y<=389)&(leather==0)
shift=plane([(953,374),(964,380),(973,376),(980,377),(981,381),(975,386),(962,387),(953,383)],2.0,f23)
light=plane([(977,372),(988,373),(998,377),(998,380),(985,381),(976,379)],2.6,f23)
variants={
799:-23*shadow,
800:-31*broad,
801:-21*shift,
802:-18*shift+9*light,
803:-27*shadow-18*shift+9*light,
804:-31*broad-25*shift+7*light,
}
V={}
for n,z in variants.items():
    out=np.asarray(np.clip(np.rint(rgb+z[...,None]*np.array([.99,1.,1.04])),0,255),dtype=np.uint8)
    ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~(guard|f23)) and not np.any(ch&(leather>0))
    V[n]=Image.fromarray(out)
    print(n,int(ch.sum()),int((ch&guard).sum()),int((ch&f23).sum()),round(float(z.min()),2))
best=int(argv[3]) if len(argv)>3 else 803
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
def crop(i,b):return i.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
def paste(p,i,title,x,y,w,h,near=False):
    rt=min(w/i.width,h/i.height)
    p.paste(i.resize((round(i.width*rt),round(i.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC),(x,y))
    ImageDraw.Draw(p).text((x+3,y-20),title,fill='#38291f',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14))
prefix='PIE_F1_F3_APOYO_Y_PLANOS_'
box=(940,357,1056,404)
pan=Image.new('RGB',(1260,1008),'#f4ede3')
for i,(title,im0) in enumerate([('Original',ref),('690',base)]+[(str(k),v) for k,v in V.items()]+[('50 %',Image.blend(ref,im,.5))]):
    x=i%3*420;y=i//3*336
    paste(pan,im0,title,x,y+22,410,178)
    paste(pan,crop(im0,box),title,x,y+224,410,107)
pan.save(prefix+'COTEJO.jpg',quality=91,optimize=True)
pan=Image.new('RGB',(880,390),'#f4ede3')
for row,b in enumerate([(1000,367,1056,403),(942,356,1003,397)]):
    for col,(t,k) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        paste(pan,crop(k,b),t,col*220,row*195+32,217,157,k is red)
pan.save(prefix+'MICRORRECORTES.png',optimize=True)
red.save(prefix+'CAMBIOS.png',optimize=True)
