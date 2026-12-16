"""Diagnostic-only: python limites.py ORIGINAL 999 1002 CSV."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref
def box(im,x,y,dx=1,dy=1):
 return float(np.median(im[y-dy-175:y+dy+1-175,x-dx-876:x+dx+1-876]))
def run(original,base,trial,out):
 ims=[read_ref(original),Image.open(base).convert('RGB'),Image.open(trial).convert('RGB')]
 with open(out,'w',newline='') as f:
  wr=csv.writer(f);wr.writerow(('id','image','sigma','x','shift_y','sample1','sample2','sample3','delta21','delta32'))
  for label,z in zip(('original','999','1002'),ims):
   assert z.size==(434,259)
   m=np.array(z.convert('L'),dtype=float)
   for sig in (.6,1.,1.4):
    p=gaussian_filter(m,sig)
    for x in range(1062,1075,2):
     for dy in (-1,0,1):
      a,b,c=(box(p,x,y+dy) for y in (390,393,397))
      wr.writerow(('A5',label,sig,x,dy,*[round(t,2) for t in (a,b,c,b-a,c-b)]))
    for x in range(1207,1226,3):
     for dy in (-1,0,1):
      a,b,c=(box(p,x,y+dy) for y in (239,244,249))
      wr.writerow(('C2',label,sig,x,dy,*[round(t,2) for t in (a,b,c,b-a,c-b)]))
if __name__=='__main__':run(*sys.argv[1:])
