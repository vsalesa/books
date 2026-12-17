"""Measure registered contact paths before drawing. ORIGINAL 999 1005 OUT.csv."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

# Direction selects the visible junction, not a purported leather width.
# The alternatives are recorded to flag branch changes outside the selected corridor.
CURVES={
    'B1_up':(-1,[(1113,302,310),(1118,304,311),(1123,305,313),
                 (1128,306,314),(1133,309,316)]),
    'B1_down':(1,[(1113,310,316),(1118,311,317),(1123,314,319),
                  (1128,316,321),(1133,318,325)]),
    'B4':(1,[(1193,345,356),(1198,344,355),(1203,343,355),
             (1208,342,354),(1213,341,354),(1218,337,349)]),
    'D4':(1,[(1249,329,339),(1254,327,336),(1259,326,335),
             (1264,325,335),(1269,325,335),(1274,324,333)]),
}

def main(original,base,study,out):
    inputs=(('original',read_ref(original)),('999',Image.open(base)),('1005',Image.open(study)))
    with open(out,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(('image','path','x','dx','sigma','y','gradient','inner_delta','rival_y','rival_gradient'))
        for name,im in inputs:
            assert im.size==(434,259)
            src=np.asarray(im.convert('L'),dtype=float)
            for sigma in (0.7,1.0,1.4):
                z=gaussian_filter(src,sigma)
                gy=np.gradient(z,axis=0)
                for key,(sign,stations) in CURVES.items():
                    for x,lo,hi in stations:
                        for dx in (-1,0,1):
                            v=z[:,x+dx-876]; g=gy[:,x+dx-876]
                            y=max(range(lo,hi+1),key=lambda j:sign*g[j-175])
                            ys=[j for j in range(lo-3,hi+4) if abs(j-y)>2]
                            rival=max(ys,key=lambda j:sign*g[j-175])
                            writer.writerow((name,key,x,dx,sigma,y,round(g[y-175],3),
                                round(v[y+2-175]-v[y-2-175],3),rival,round(g[rival-175],3)))
if __name__=='__main__':
    main(*sys.argv[1:])
