"""Measure A2's inner valley and B4's rise/fall, apart from the exterior."""
import argparse,csv
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim

SPECS={
 'A2':((1122,1128),(1118,299,1130,321),
       (('valley',-1,306,310),('existing_edge',1,312,319))),
 'B4':((1207,1215),(1204,339,1219,360),
       (('upper_return',1,344,349),('lower_fall',-1,350,355))),
}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','retained','candidate','csv','plate'):
  p.add_argument(name)
 a=p.parse_args()
 ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
 assert all(v.shape==(259,434,3) for v in ims)
 o=Image.new('RGB',(480,310),'#f4ede3')
 d=ImageDraw.Draw(o)
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('zone','image','sigma','x','transition','y','strength'))
  for idx,(key,(xs,(l,t,r,b),transitions)) in enumerate(SPECS.items()):
   oy=idx*149+16
   for j,(im,tag) in enumerate(zip(ims,('ref','992','1043'))):
    ox=j*160+4;s=6
    d.text((ox,oy-14),f'{key} {tag}',fill='black')
    o.paste(asim(im[t-175:b-175,l-876:r-876]).resize(((r-l)*s,(b-t)*s),Image.Resampling.NEAREST),(ox,oy))
    for sigma in [.65,1.15,1.65]:
     z=gaussian_filter(lum(im),sigma)
     for x in range(xs[0],xs[1]+1):
      g=np.diff(z[t-175:b+1-175,x-876])
      for n,sign,lo,hi in transitions:
       peaks=[h for h in find_peaks(sign*g,height=4)[0] if lo<=t+h+.5<=hi]
       h=max(peaks,key=lambda h:sign*g[h],default=None)
       w.writerow((key,tag,sigma,x,n,*([t+h+.5,round(float(sign*g[h]),3)] if h is not None else ['',''])))
       if sigma==1.15 and h is not None:
        px=ox+(x-l)*s+s/2;py=oy+(h+1)*s
        d.ellipse((px-2,py-2,px+2,py+2),fill='#ffd330' if sign<0 else '#18e3ed')
 o.save(a.plate,quality=94)
if __name__=='__main__':main()
