"""Measure the untouched entrance of A1 and A3 on registered images."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
def read(p):return np.asarray(Image.open(p).convert("RGB"),float)@[.2126,.7152,.0722]
def rows(ref,base,study):
    y,x=np.indices((259,434),dtype=float)
    a=map_coordinates(read(ref),(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y),order=1)
    yield ['image','zone','section','valley_px','edge_or_sample_px','valley_Yp','receiver_Yp','rise_Yp','clipped']
    for name,v0 in [('reference',a),('1008',read(base)),('1009',read(study))]:
        assert v0.shape==a.shape
        v=gaussian_filter(v0,.8)
        q=lambda xx,yy:float(v[yy-175,xx-876])
        for xx,yc in [(952,312),(955,310),(958,309),(960,307),(962,306),(965,304),(968,304),(970,303)]:
            hi=yc+1;lo=yc-9
            edge=max(range(yc-2,yc+3),key=lambda j:q(xx,j+1)-q(xx,j-1))
            i=min(range(lo,hi+1),key=lambda j:q(xx,j))
            lower=float(np.mean([q(xx,j) for j in range(edge+3,edge+6)]))
            yield name,'A1',xx,i,edge,round(q(xx,i),1),round(lower,1),round(lower-q(xx,i),1),int(i in (lo,hi) or edge in (yc-2,yc+2))
        for yy in (324,327,330,333,336,339,342):
            lo,hi=(1058,1065) if yy<335 else (1061,1067)
            i=min(range(lo,hi+1),key=lambda j:q(j,yy))
            j=i+4
            yield name,'A3',yy,i,j,round(q(i,yy),1),round(q(j,yy),1),round(q(j,yy)-q(i,yy),1),int(i in (lo,hi))
if __name__=="__main__":csv.writer(sys.stdout,lineterminator="\n").writerows(rows(*sys.argv[1:]))
