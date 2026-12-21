"""Audit B3/C2 normals at held-out stations; does not draw."""
import argparse,csv
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
from lote_planos_1015 import registered,lum

# From trial 1017 positions; hold-out stations use x between original knots.
PLANS={
 'B3':([1131,1134,1137,1140,1143,1145,1147],[319,320,321,325,327,328,327], [1132,1133,1135,1136,1138,1139,1141,1142,1144,1146]),
 'C2':([1213,1216,1218,1220,1224,1228,1230],[232,233,235,235,236,237,237],[1214,1215,1217,1219,1221,1222,1223,1225,1226,1227,1229])
}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','retained','candidate','csv'):p.add_argument(name)
 a=p.parse_args()
 ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
 assert all(v.shape==(259,434,3) for v in ims)
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('id','image','sigma','x','y','normal_px','signed_Y_step'))
  for k,(xs,ys,ss) in PLANS.items():
   off=np.arange(-9,9.5,.5)
   for x in ss:
    y=np.interp(x,xs,ys)
    slope=(np.interp(x+1,xs,ys)-np.interp(x-1,xs,ys))/2
    norm=np.hypot(slope,1)
    coords=[y-175+off/norm,x-876-off*slope/norm]
    for name,im in zip(('ref','992','1042'),ims):
     for sigma in (.65,1.15,1.65):
      z=map_coordinates(gaussian_filter(lum(im),sigma),coords,order=1)
      w.writerows((k,name,sigma,x,f'{y:.2f}',f'{u:.2f}',f'{v:.3f}') for u,v in zip(off[:-1]+.25,np.diff(z)*2))
if __name__=='__main__':main()
