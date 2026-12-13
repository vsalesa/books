"""Diagnóstico F4: referencia nativa transformada uniformemente; no es plantilla anatómica.
Coloca original.png, CUENCO_MONTAJE_SEPIA.ora y la última capa aceptada para el estudio junto a este script.
Genera el recorte de inspección, no cambia el dibujo.
"""
from PIL import Image,ImageDraw
from io import BytesIO
from zipfile import ZipFile
r=Image.open('original.png').convert('RGB')
with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z: m=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
p=Image.open('PIE_DEDOS_CORRECCION_CAPA.png');m.paste(p,(886,314),p)
print(r.size,m.size)
sx=r.width/m.width;sy=r.height/m.height
nat=lambda x,y:complex(x*sx,y*sy)
c0=complex(879,383);c1=complex(1290,330)
r0=nat(882,387);r1=nat(1277,344)
z=(r1-r0)/(c1-c0);a=r0-z*c0
q=lambda x,y:a+z*complex(x,y)
# Independent visual locator at fastening knot, with no authority as anatomy.
# Mark manually on each image; tolerance is not a fit parameter.
expected=q(1246,199); observed=nat(1243,240)
print('holdout native residual',expected-observed, 'montage equiv',abs(expected-observed)/abs(z))
local=r.transform(m.size,Image.Transform.AFFINE,(z.real,-z.imag,a.real,z.imag,z.real,a.imag),resample=Image.Resampling.BICUBIC)
crop=(936,334,1056,410);f=5
out=Image.new('RGB',(1200,380))
for i,im in enumerate((local,m)):
 out.paste(im.crop(crop).resize((600,380)),(i*600,0))
 d=ImageDraw.Draw(out)
 for n in range(940,1060,10):
  x=(n-crop[0])*f+i*600; d.line((x,0,x,380),fill='#b46457');d.text((x+1,0),str(n))
 for n in range(340,410,10):
  y=(n-crop[1])*f;d.line((i*600,y,(i+1)*600,y),fill='#b46457');d.text((i*600+1,y),str(n))
out.save('PIE_COTEJO_PROPORCION_LOCAL.jpg', quality=89, optimize=True)
