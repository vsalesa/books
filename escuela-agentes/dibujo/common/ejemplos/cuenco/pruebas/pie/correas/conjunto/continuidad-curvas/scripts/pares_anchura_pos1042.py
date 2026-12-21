"""Measure opposing edges; reliability gate, no image editing."""
import argparse,csv
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
from lote_planos_1015 import registered,lum

# axis, station, nominal center, center tangent, half windows for negative/positive slopes.
# Windows come from the aligned original/1042 plate, not from either image's maxima.
PLANS={
 'A': ('y', 336, 1085, .26, (-32,-12),(13,38)),
 'B': ('x', 1160, 306, .40, (-29,-10),(10,32)),
 'C': ('x', 1172, 206, .39, (-24,-6),(6,24)),
 'D': ('y', 284, 1286, .18, (-30,-7),(3,21)),
}
SIGMAS=(.65,1.15,1.65)
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','retained','candidate','csv'):p.add_argument(name)
 a=p.parse_args()
 src=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
 assert all(v.shape==(259,434,3) for v in src)
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('zone','station','image','sigma','negative_px','positive_px','negative_Y','positive_Y','separation_px'))
  for k,(axis,a0,c0,slope,nwin,pwin) in PLANS.items():
   offsets=np.arange(nwin[0]-1,pwin[1]+1.5,.5); at=offsets[:-1]+.25
   norm=np.hypot(slope,1)
   for label,im in zip(('ref','992','1042'),src):
    for sigma in SIGMAS:
     field=gaussian_filter(lum(im),sigma)
     for st in range(a0-8,a0+9,2):
      center=c0+slope*(st-a0)
      base=st-offsets*slope/norm; cross=center+offsets/norm
      x,y=(base,cross) if axis=='x' else (cross,base)
      diff=2*np.diff(map_coordinates(field,[y-175,x-876],order=1))
      pair=[]
      for sign,(lo,hi) in ((-1,nwin),(1,pwin)):
       j=np.flatnonzero((at>=lo)&(at<=hi))
       idx=j[np.argmax(sign*diff[j])]
       pair.append((float(at[idx]),float(sign*diff[idx])))
      (n,ns),(q,qs)=pair
      w.writerow((k,st,label,sigma,n,q,round(ns,3),round(qs,3),q-n))
if __name__=='__main__':main()
