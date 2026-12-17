"""Fixed low-frequency probes beneath the A4 turn and off the A5 tab."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
def read(p):return np.asarray(Image.open(p).convert("RGB"),float)@[.2126,.7152,.0722]
def rows(ref,base,study):
    y,x=np.indices((259,434),dtype=float)
    a=map_coordinates(read(ref),(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y),order=1)
    yield ['image','zone','section','first','second','third','first_to_second','second_to_third','clipped']
    for name,v0 in [('reference',a),('1008',read(base)),('1009',read(study))]:
        assert v0.shape==a.shape
        v=gaussian_filter(v0,1.05)
        for yy in range(354,371,2):
            q=lambda xx:float(v[yy-175,xx-876])
            lo,hi=(1107,1117) if yy<365 else (1107,1115)
            i=min(range(lo,hi+1),key=q)
            z=[q(i-4),q(i),q(i+5)]
            yield name,'A4',yy,i-4,i,i+5,round(z[1]-z[0],1),round(z[2]-z[1],1),int(i in (lo,hi))
        for xx in range(1058,1081,2):
            q=lambda yy:float(v[yy-175,xx-876])
            yy=max(range(397,404),key=q)
            z=[np.mean([q(i) for i in range(390,394)]),q(yy),np.mean([q(i) for i in range(404,408)])]
            yield name,'A5',xx,392,yy,406,round(z[1]-z[0],1),round(z[2]-z[1],1),int(yy in (397,403))
if __name__=="__main__":csv.writer(sys.stdout,lineterminator="\n").writerows(rows(*sys.argv[1:]))
