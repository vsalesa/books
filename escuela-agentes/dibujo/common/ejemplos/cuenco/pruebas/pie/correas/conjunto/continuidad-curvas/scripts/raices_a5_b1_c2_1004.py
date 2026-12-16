"""Diagnostic-only: python raices_a5_b1_c2_1004.py ORIGINAL 999 1003 1004 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

STATIONS={"A5":((1066,386),(1068,386),(1070,386),(1072,386)),
          "B1":((1113,305),(1117,307),(1121,308),(1125,309),(1129,311)),
          "C2":((1194,225),(1198,227),(1202,228),(1206,229),(1210,231))}

def main(original,base,control,trial,out):
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","id","x","dx","sigma","dark_at","dark_gradient",
                         "root_to_sink","sink_to_receiver"))
        for label,im in (("original",read_ref(original)),("999",Image.open(base)),
                         ("1003",Image.open(control)),("1004",Image.open(trial))):
            assert im.size==(434,259)
            src=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0.7,1.0,1.4):
                z=gaussian_filter(src,sigma)
                gy=np.gradient(z,axis=0)
                for ident,stations in STATIONS.items():
                    for x,y in stations:
                        for shift in (-1,0,1):
                            v=z[:,x+shift-876];g=gy[:,x+shift-876]
                            def value(lo,hi):
                                return float(np.median(v[y+lo-175:y+hi+1-175]))
                            if ident=="A5":
                                a,b,c=value(-4,-2),value(2,5),value(9,11)
                                lo,hi=-1,6
                            elif ident=="B1":
                                a,b,c=value(-5,-3),value(1,4),value(8,10)
                                lo,hi=-3,4
                            else:
                                a,b,c=value(-5,-2),value(1,3),value(5,7)
                                lo,hi=-3,3
                            i=y+lo+int(np.argmin(g[y+lo-175:y+hi+1-175]))
                            writer.writerow((label,ident,x,shift,sigma,i,round(float(g[i-175]),2),
                                             round(a-b,2),round(c-b,2)))
if __name__=="__main__":
    main(*sys.argv[1:])
