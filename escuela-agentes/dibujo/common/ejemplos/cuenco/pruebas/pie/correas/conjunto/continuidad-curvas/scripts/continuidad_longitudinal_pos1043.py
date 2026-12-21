"""Audit longitudinal start/exit and separate contrast from material width."""
import argparse,csv
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
from lote_planos_1015 import registered,lum

PLANS={
 'A3':('y',[319,323,326,329,332,335,338,341,344,351],
        [1060,1061.5,1063.5,1064.5,1064.5,1065.5,1066.5,1067.5,1068.5,1071],(323,346)),
 'B3':('x',[1125,1129,1131,1134,1137,1140,1144,1148],
        [310,312,313,315,316,318,320,322],(1129,1141)),
}
def audit(ref,old,new):
 for k,(axis,xs,ys,(lo,hi)) in PLANS.items():
  ss=np.arange(xs[0],xs[-1]+1)
  center=np.interp(ss,xs,ys)
  tangent=np.gradient(center)
  norm=np.hypot(1,tangent)
  d=np.linspace(-6,6,25)[None,:]
  along=ss[:,None]-d*tangent[:,None]/norm[:,None]
  cross=center[:,None]+d/norm[:,None]
  x,y=(along,cross) if axis=='x' else (cross,along)
  n=d[0]
  for tag,im in zip(('ref','1042','1043'),(ref,old,new)):
   for s in (.65,1.15,1.65):
    vals=map_coordinates(gaussian_filter(im,s),[y-175,x-876],order=1)
    left=vals[:,(n>=-5)&(n<=-3)].mean(axis=1)
    right=vals[:,(n>=3)&(n<=5)].mean(axis=1)
    core=vals[:,(n>=-1)&(n<=1)].mean(axis=1)
    rise=right-left
    relief=core-.5*(left+right)
    shift=np.gradient(relief)
    for i,a in enumerate(ss):
     tag2='entry' if a<=lo+1 else 'exit' if a>=hi-1 else 'middle'
     yield (k,tag,s,int(a),tag2,*np.round((rise[i],relief[i],shift[i]),4))
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','candidate_before','candidate_after','csv'):p.add_argument(name)
 a=p.parse_args()
 ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.candidate_before,a.candidate_after)]
 assert all(v.shape==(259,434,3) for v in ims)
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('id','image','sigma','station','section','rise','core_vs_flanks','longitudinal_relief_step'))
  w.writerows(audit(*map(lum,ims)))
if __name__=='__main__':main()
