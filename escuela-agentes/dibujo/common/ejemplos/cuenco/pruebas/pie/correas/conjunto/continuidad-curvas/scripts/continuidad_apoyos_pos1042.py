"""Audit signed changes along the A5/B4/D4 contact reference lanes."""
import argparse,csv
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum,registered

# (station x, expected y, sign), on different faces not yet compared as a pair.
LANES={
 'A5_sombra_alta':([1124,1127,1130,1133,1136,1139],[370.5,369.5,368.5,365.5,364.5,362.5],-1),
 'A5_retorno':([1124,1127,1130,1133,1136,1139],[375.5,373.5,373.5,371.5,369.5,368.5],1),
 'B4_canto':([1218,1221,1224,1227,1230],[346.5,342.5,342.5,335.5,337.5],1),
 'D4_canto_alto':([1236,1239,1242,1245,1248],[335.5,334.5,334.5,333.5,333.5],1),
}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','candidate','csv'):p.add_argument(name)
 a=p.parse_args()
 ims=[registered(a.original),np.asarray(Image.open(a.candidate).convert('RGB'),float)]
 assert all(v.shape==(259,434,3) for v in ims)
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('lane','image','sigma','x','expected_y','signed_at_expected','peak_y','signed_peak'))
  for label,im in zip(('ref','1042'),ims):
   for sigma in (.65,1.15,1.65):
    z=gaussian_filter(lum(im),sigma)
    for k,(xs,ys,sign) in LANES.items():
     for x,y in zip(xs,ys):
      iy=int(y)-175
      ns=np.arange(iy-2,iy+3)
      v=sign*(z[ns+1,x-876]-z[ns,x-876]);j=int(np.argmax(v))
      w.writerow((k,label,sigma,x,y,round(float(v[2]),4),ns[j]+175.5,round(float(v[j]),4)))
if __name__=='__main__':main()
