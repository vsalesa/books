"""Locate three material transitions before changing C1, C3 and D4."""
import argparse,csv
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim

# Only compare peaks in the intervals that were audited on clean crops.
TESTS={
 'C1':((1196,1206),(1190,216,1210,235),(
     ('inner',1,lambda x:222+(x-1196)*.25,2.4),
     ('outline',1,lambda x:229+(x-1196)*.4,2.4))),
 'C3':((1248,1251),(1240,210,1257,229),(
     ('early_fall',-1,lambda x:214+(x-1248)*.35,2.0),
     ('fold_fall',-1,lambda x:218.5+(x-1248)*.25,2.0))),
 'D4':((1239,1248),(1234,337,1253,354),(
     ('inner_fall',-1,lambda x:345-(x-1239)*.26,2.8),
     ('base_contact',1,lambda x:348.5-(x-1239)*.17,2.6))),
}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','retained','candidate','csv','plate'):
  p.add_argument(name)
 a=p.parse_args()
 ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
 assert all(v.shape==(259,434,3) for v in ims)
 o=Image.new('RGB',(468,382),'#f4ede3')
 d=ImageDraw.Draw(o)
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('zone','image','sigma','x','transition','y','strength'))
  for idx,(key,(xs,(l,t,r,b),transitions)) in enumerate(TESTS.items()):
   oy=idx*126+18
   for j,(im,tag) in enumerate(zip(ims,('ref','992','1043'))):
    ox=j*156+4;s=5
    d.text((ox,oy-15),f'{key} {tag}',fill='black')
    o.paste(asim(im[t-175:b-175,l-876:r-876]).resize(((r-l)*s,(b-t)*s),Image.Resampling.NEAREST),(ox,oy))
    for sigma in (.65,1.15,1.65):
     z=gaussian_filter(lum(im),sigma)
     for x in range(xs[0],xs[1]+1):
      g=np.diff(z[t-175:b+1-175,x-876])
      for i,(name,sign,prior,radius) in enumerate(transitions):
       target=prior(x)
       peaks=[h for h in find_peaks(sign*g,height=3)[0] if abs(t+h+.5-target)<=radius]
       h=max(peaks,key=lambda h:sign*g[h],default=None)
       w.writerow((key,tag,sigma,x,name,*([t+h+.5,round(float(sign*g[h]),3)] if h is not None else ['',''])))
       if sigma==1.15 and h is not None:
        px=ox+(x-l)*s+2;py=oy+(t+h+1-t)*s
        d.ellipse((px-2,py-2,px+2,py+2),fill='#ffd330' if i==0 else '#18e3ed')
 o.save(a.plate,quality=94)
if __name__=='__main__':main()
