"""Measure longitudinal contact corridors, retaining low-signal and boundary flags."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
def read(p):
    return np.asarray(Image.open(p).convert("RGB"),float)@[.2126,.7152,.0722]
def diag(ref,base,study):
    y,x=np.indices((259,434),dtype=float)
    a=map_coordinates(read(ref),(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y),order=1)
    yield ['image','zone','x','valley_y','crest_y','valley_to_crest','crest_to_receiver','valley_clipped','crest_clipped']
    for name,v0 in [('reference',a),('1008',read(base)),('1009',read(study))]:
        assert v0.shape==a.shape
        v=gaussian_filter(v0,1.1)
        for k,stations,guess in [('B4',list(range(1184,1219,2)),[361,360,360,359,359,358,357,356,355,354,353,352,352,352,352,351,350,349]),('D4',list(range(1241,1272,2)),[340,339,339,338,337,337,336,335,334,334,333,332,332,331,330,330])]:
            for xx,center in zip(stations,guess,strict=True):
                q=lambda yy:v[yy-175,xx-876]
                lo,hi=center-12,center-4
                vly=min(range(lo,hi+1),key=q)
                ll,hh=center-3,center+3
                top=max(range(ll,hh+1),key=q)
                ctl=np.mean([q(j) for j in range(center+6,center+9)])
                yield name,k,xx,vly,top,round(float(q(top)-q(vly)),1),round(float(ctl-q(top)),1),int(vly in (lo,hi)),int(top in (ll,hh))
if __name__=="__main__":csv.writer(sys.stdout,lineterminator="\n").writerows(diag(*sys.argv[1:]))
