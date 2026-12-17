"""Separate the knot crest from the dangling cord, and the C4 turn from its outer edge."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
def read(path,ref=False):
    a=np.asarray(Image.open(path).convert('RGB'),dtype=float) @ [.2126,.7152,.0722]
    if ref:
        y,x=np.indices((259,434),dtype=float)
        a=map_coordinates(a,(237.47354+1.32193154*y+.03077790*x,
                              1222.65518+1.3210791*x-.03008875*y),order=1)
    assert a.shape==(259,434)
    return a
assert len(sys.argv)==4
w=csv.writer(sys.stdout)
w.writerow(('image','id','sigma','station','signal_1','signal_2','control'))
for tag,path in zip(('ref','999','1007'),sys.argv[1:]):
    a=read(path,tag=='ref')
    for s in (0,1.15):
        v=gaussian_filter(a,s) if s else a
        for y in range(225,245,2):
            def med(lo,hi):return np.median(v[y-176:y-173,lo-876:hi+1-876])
            vals=(med(1236,1240)-med(1230,1232),med(1236,1240)-med(1243,1246),med(1250,1252)-med(1247,1249))
            w.writerow((tag,'C3',s,y,*(round(z,2) for z in vals)))
        for x in range(1258,1285,2):
            def med(lo,hi):return np.median(v[lo-175:hi+1-175,x-877:x-874])
            vals=(med(220,222)-med(214,216),med(225,227)-med(220,222),med(232,234)-med(227,229))
            w.writerow((tag,'C4',s,x,*(round(z,2) for z in vals)))
