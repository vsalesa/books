"""Diagnostic only; fixed registration from 1001. Usage: python registrar_a_1007.py ORIGINAL 999 1007 > data.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

def read(path, ref=False):
    a=np.asarray(Image.open(path).convert('RGB'),dtype=float) @ [.2126,.7152,.0722]
    if ref:
        y,x=np.indices((259,434),dtype=float)
        a=map_coordinates(a,(237.47354+1.32193154*y+.03077790*x,
                              1222.65518+1.3210791*x-.03008875*y),order=1)
    assert a.shape==(259,434)
    return gaussian_filter(a,1.35)-gaussian_filter(a,5)

# The A boxes are evidence regions, not contour anchors. External controls
# sample different anatomical/material boundaries; toe is held out.
SITES=[('sole_front','control',900,407),('sole_mid','control',1145,394),
       ('cord_end','control',1233,345),('heel_outer','control',1288,312),
       ('toe_end','holdout',956,389),('A_left_run','A',976,310),
       ('A_crest','A',1053,253),('A_inner_turn','A',1064,346),
       ('A_outer_turn','A',1116,356),('A_seat','A',1069,392)]
R=10
def patch(a,x,y):
    return a[y-175-R:y-175+R+1,x-876-R:x-876+R+1].ravel()
def scores(a,t,x,y):
    t=t-t.mean()
    def corr(dx,dy):
        b=patch(a,x+dx,y+dy)
        b=b-b.mean()
        return np.dot(t,b)/max(np.linalg.norm(t)*np.linalg.norm(b),1e-12)
    z=sorted(((corr(dx,dy),dx,dy) for dx in range(-10,11) for dy in range(-10,11)),reverse=True)
    s,dx,dy=z[0]
    alt=max(v for v,i,j in z if max(abs(i-dx),abs(j-dy))>=4)
    return corr(0,0),s,dx,dy,s-alt
ref=read(sys.argv[1],True)
out=csv.writer(sys.stdout)
out.writerow(('study','site','role','x','y','ncc_fixed','ncc_best','dx','dy','margin','unique_interior'))
for study,path in zip(('999','1007'),sys.argv[2:]):
    a=read(path)
    for name,role,x,y in SITES:
        fixed,s,dx,dy,margin=scores(a,patch(ref,x,y),x,y)
        ok=s>=.55 and margin>=.10 and max(abs(dx),abs(dy))<10
        out.writerow((study,name,role,x,y,f'{fixed:.3f}',f'{s:.3f}',dx,dy,f'{margin:.3f}',int(ok)))
