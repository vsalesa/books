"""Diagnostics only: separate the contact ramp from adjacent dark and bright planes.
Usage: python separar_contactos_b4_c3.py ORIGINAL.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png
"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d, map_coordinates
from scipy.signal import find_peaks
def read(path,ref=False):
    a=np.asarray(Image.open(path).convert('RGB'),dtype=float) @ [.2126,.7152,.0722]
    if ref:
        y,x=np.indices((259,434),dtype=float)
        a=map_coordinates(a,(237.47354+1.32193154*y+.03077790*x,
                              1222.65518+1.3210791*x-.03008875*y),order=1)
    assert a.shape==(259,434)
    return a
# Project from the darker side of the visible contact toward the brighter side.
SITES={'B4':[(1193,350,.16,1),(1198,349,.16,1),(1203,348,.17,1),(1208,347,.14,1),(1213,347,.08,1),(1218,346,.08,1)],
       'C3':[(1233,240,1,.20),(1232,243,1,.20),(1232,246,1,.22),(1231,249,1,.12),(1230,252,1,.20),(1229,255,1,.20)]}
def probe(a,x,y,nx,ny,d,sigma):
    n=np.hypot(nx,ny); nx/=n; ny/=n
    t=np.arange(-13,14)
    v=gaussian_filter1d(map_coordinates(a,(y+nx*d+ny*t-175,x-ny*d+nx*t-876),order=1),sigma)
    g=np.gradient(v)
    ps=sorted((int(i) for i in find_peaks(g)[0] if 7<=i<=19 and g[i]>=2.8),key=lambda q:-g[q])
    if not ps or any(abs(q-ps[0])>=4 and g[q]>=.8*g[ps[0]] for q in ps[1:]):
        return None
    i=ps[0]
    return (i-13,v[i+3]-v[i-3],np.median(v[:4]),np.median(v[-4:]))
w=csv.writer(sys.stdout)
w.writerow(('image','id','x','y','nx','ny','valid','offset','rise6','entry_plane','exit_plane'))
assert len(sys.argv)==4
for tag,path in zip(('ref','999','1007'),sys.argv[1:]):
    a=read(path,tag=='ref')
    for zone,pts in SITES.items():
        for x,y,nx,ny in pts:
            v=[z for d in (-2,0,2) for s in (1,1.8) if (z:=probe(a,x,y,nx,ny,d,s)) is not None]
            cols=list(zip(*v))
            stable=len(v)>=5 and max(cols[0])-min(cols[0])<=4
            w.writerow((tag,zone,x,y,nx,ny,len(v),*(round(float(np.median(c)),2) for c in cols)) if stable else
                       (tag,zone,x,y,nx,ny,len(v),'','','',''))
