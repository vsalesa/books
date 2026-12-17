"""Measure the exposed leather/skin contact, not strap width.
Usage: python recorrido_a1_1007.py ORIGINAL.png SELECCION_999_ESTUDIO.png DONANTES_1007_ESTUDIO.png
"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d, map_coordinates
from scipy.signal import find_peaks

BANDS=((950,299,321),(960,294,314),(970,290,311),(980,287,308),
       (990,285,306),(1000,285,306),(1010,285,306),(1020,287,308))
def read(path,ref=False):
    a=np.asarray(Image.open(path).convert('RGB'),dtype=float) @ [.2126,.7152,.0722]
    if ref:
        y,x=np.indices((259,434),dtype=float)
        a=map_coordinates(a,(237.47354+1.32193154*y+.03077790*x,
                              1222.65518+1.3210791*x-.03008875*y),order=1)
    assert a.shape==(259,434)
    return a
def edge(v,left,right,sigma):
    g=np.gradient(gaussian_filter1d(v,sigma))
    p=sorted((i for i in find_peaks(g)[0] if left<=i+175<=right),key=lambda i:-g[i])
    if not p or g[p[0]]<2.8:
        return None
    if any(abs(q-p[0])>=4 and g[q]>=.8*g[p[0]] for q in p[1:]):
        return None
    return p[0]+175
w=csv.writer(sys.stdout)
w.writerow(('image','x','min_y','max_y','valid_probes','min_edge','max_edge','median_edge','status'))
for label,name in zip(('ref','999','1007'),sys.argv[1:]):
    a=read(name,label=='ref')
    for x,lo,hi in BANDS:
        hits=[edge(a[:,x+dx-876],lo,hi,s) for dx in (-2,0,2) for s in (1,1.8)]
        valid=[z for z in hits if z is not None]; n=len(valid)
        med=float(np.median(valid)) if n>=5 and max(valid)-min(valid)<=4 else ''
        w.writerow((label,x,lo,hi,n,min(valid,default=''),max(valid,default=''),med,'stable_tonal' if med!='' else 'ambiguous'))
