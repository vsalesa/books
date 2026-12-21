"""Audit competing positive peaks and continuation beyond proposed edit windows."""
import argparse,csv
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
from lote_planos_1015 import lum,registered

PLANS={'A4':(319,351,1098,1136),'D2':(248,297,1275,1306)}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','candidate','csv'):p.add_argument(name)
 a=p.parse_args()
 ims=[registered(a.original),np.asarray(Image.open(a.candidate).convert('RGB'),float)]
 assert all(v.shape==(259,434,3) for v in ims)
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('zone','image','sigma','y','x','positive_Y','rank'))
  for k,(y0,y1,x0,x1) in PLANS.items():
   for name,im in zip(('ref','1042'),ims):
    for sigma in (.65,1.15,1.65):
     z=gaussian_filter(lum(im),sigma)
     for y in range(y0,y1+1):
      g=np.diff(z[y-175,x0-876:x1+1-876])
      peaks=find_peaks(g)[0]
      valid=sorted((int(i) for i in peaks if g[i]>=3),key=lambda i:(-g[i],i))
      w.writerows((k,name,sigma,y,i+x0+.5,round(float(g[i]),3),j) for j,i in enumerate(valid,1))
if __name__=='__main__':main()
