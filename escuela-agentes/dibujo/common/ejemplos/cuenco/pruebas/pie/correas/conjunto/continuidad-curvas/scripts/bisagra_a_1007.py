"""Diagnostic A1-A3: track the dark trough separately from return into leather."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d, map_coordinates
from scipy.signal import find_peaks
# (x, y, nx, ny), with normal directed from skin into leather.
SITES=[(1020,299,0,-1),(1028,301,.21,-.98),(1036,303,.37,-.93),
       (1043,308,.57,-.82),(1050,314,.72,-.69),(1055,322,.91,-.41),
       (1059,331,.97,-.24),(1061,339,.99,-.12),(1064,347,1,0)]
def read(path,ref=False):
    a=np.asarray(Image.open(path).convert('RGB'),dtype=float) @ [.2126,.7152,.0722]
    if ref:
        y,x=np.indices((259,434),dtype=float)
        a=map_coordinates(a,(237.47354+1.32193154*y+.03077790*x,
                              1222.65518+1.3210791*x-.03008875*y),order=1)
    assert a.shape==(259,434)
    return a
def edge(g,ids):
    peaks=sorted((int(i) for i in find_peaks(g)[0] if i in ids and g[i]>=2.8),key=lambda q:-g[q])
    if not peaks or any(abs(q-peaks[0])>=4 and g[q]>=.8*g[peaks[0]] for q in peaks[1:]):
        return None
    return peaks[0]
def probe(a,x,y,nx,ny,d,sigma):
    n=np.hypot(nx,ny); nx/=n; ny/=n
    t=np.arange(-15,16)
    v=gaussian_filter1d(map_coordinates(a,(y+nx*d+ny*t-175,x-ny*d+nx*t-876),order=1),sigma)
    g=np.gradient(v)
    i=edge(-g,range(7,22))
    if i is None:return None,None
    j=edge(g,range(i+2,min(i+12,27)))
    return i-15,None if j is None else j-i

def valid(xs):
    a=[x for x in xs if x is not None]
    return len(a),round(float(np.median(a)),1) if len(a)>=5 and max(a)-min(a)<=4 else ''
w=csv.writer(sys.stdout)
w.writerow(('image','x','y','nx','ny','down_probe_count','down_offset','return_probe_count','return_gap'))
assert len(sys.argv)==4
for tag,path in zip(('ref','999','1007'),sys.argv[1:]):
    a=read(path,tag=='ref')
    for x,y,nx,ny in SITES:
        q=[probe(a,x,y,nx,ny,d,s) for d in (-2,0,2) for s in (1,1.8)]
        down,gap=zip(*q)
        w.writerow((tag,x,y,nx,ny,*valid(down),*valid(gap)))
