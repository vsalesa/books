"""Diagnostic map on the unchanged original and candidate; no study render."""
import argparse
import numpy as np
from PIL import Image,ImageDraw
from lote_planos_1015 import registered,asim,lum
from preparacion_remates_pos1042 import fields

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','candidate','map'):p.add_argument(name)
 a=p.parse_args()
 ref=registered(a.original); b=np.asarray(Image.open(a.candidate).convert('RGB'),float)
 regs=[]
 for k,sl,d,_ in fields(lum(ref),lum(b)):
  yy,xx=np.where(abs(d)>1e-7)
  x=xx+sl[1].start; y=yy+sl[0].start
  regs.append((k,int(min(x)),int(min(y)),int(max(x)),int(max(y)),len(x)))
 assert len(regs)>=10
 canvas=Image.new('RGB',(886,544),'#f9f1e4')
 draw=ImageDraw.Draw(canvas)
 for j,(im,label) in enumerate(((ref,'ORIGINAL'),(b,'1042 / CANDIDATE'))):
  ox=6+j*440;oy=28
  canvas.paste(asim(im),(ox,oy))
  draw.text((ox,8),label,fill='black')
  for i,(k,l,t,r,z,n) in enumerate(regs,1):
   draw.rectangle((ox+l,oy+t,ox+r,oy+z),outline='#be3327',width=1)
   row=(i-1)%5; col=(i-1)//5
   draw.text((ox+col*200,302+row*23),f'{i:02} {k}  x{l+876}-{r+876} y{t+175}-{z+175}', fill='#92241f')
  for i,(k,l,t,r,z,n) in enumerate(regs,1):
   mx=(l+r)//2; my=(t+z)//2
   px=max(8,min(411,mx+(-43 if k=='C2' else 12))); py=max(4,min(236,my+(11 if k=='C2' else 15 if k in ('A5','D3l') else -17)))
   draw.line((ox+mx,oy+my,ox+px,oy+py),fill='#7c170f',width=1)
   draw.rectangle((ox+px-2,oy+py-2,ox+px+17,oy+py+12),fill='#fff5e3',outline='#7c170f')
   draw.text((ox+px,oy+py),f'{i:02}',fill='#7c170f')
 canvas.crop((0,0,886,425)).save(a.map,quality=95)
if __name__=='__main__':main()
