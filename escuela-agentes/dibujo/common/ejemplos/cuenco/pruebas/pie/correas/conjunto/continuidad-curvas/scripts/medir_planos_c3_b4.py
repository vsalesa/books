import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
ref,study=sys.argv[1:3]
a=np.asarray(Image.open(ref).convert('RGB'),float)@np.array([.2126,.7152,.0722])
y,x=np.indices((259,434),dtype=float)
r=map_coordinates(a,(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y),order=1)
s=np.asarray(Image.open(study).convert('RGB'),float)@np.array([.2126,.7152,.0722])
assert s.shape==r.shape
out=csv.writer(sys.stdout,lineterminator='\n');out.writerow(['image','zone','section','first_px','second_px','first_minus_valley','second_minus_valley','second_minus_receiver'])
for name,img in [('reference',r),('1008',s)]:
 v=gaussian_filter(img,.8)
 for yy in (232,234,236,238):
  q=lambda x:v[yy-175,x-876]
  i=max(range(1232,1239),key=q);j=max(range(1239,1245),key=q)
  z=min(q(k) for k in range(i,j+1))
  out.writerow([name,'C3',yy,i,j,round(q(i)-z,1),round(q(j)-z,1),''])
 for xx, lo,hi in [(1190,354,362),(1195,350,360),(1200,347,357),(1205,347,355),(1210,346,354),(1215,343,352)]:
  q=lambda y:v[y-175,xx-876]
  j=max(range(lo,hi+1),key=q)
  out.writerow([name,'B4',xx,'',j,'','',round(q(j)-np.median([q(i) for i in [363,364,365]]),1)])
