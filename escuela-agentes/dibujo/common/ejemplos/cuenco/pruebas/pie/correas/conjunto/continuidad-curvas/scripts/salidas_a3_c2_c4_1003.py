"""Diagnostic-only: python salidas_a3_c2_c4_1003.py ORIGINAL 999 1003 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

STATIONS={"A3":(338,342,346,350),"C2":(1204,1207,1210,1213),
          "C4":(218,220,222,224,226)}

def main(original,base,trial,out):
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","id","station","offset","sigma",
                         "first_at","first_gradient","second_at","second_gradient"))
        for label,im in (("original",read_ref(original)),("999",Image.open(base)),
                         ("1003",Image.open(trial))):
            assert im.size==(434,259)
            src=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0.7,1.0,1.4):
                z=gaussian_filter(src,sigma)
                gx=np.gradient(z,axis=1)
                gy=np.gradient(z,axis=0)
                for ident,stations in STATIONS.items():
                    for t in stations:
                        for shift in (-1,0,1):
                            v,off=(gy[:,t+shift-876],175) if ident=="C2" else (gx[t+shift-175],876)
                            def p(a,b,mode):
                                k=a+int(mode(v[a-off:b+1-off]))
                                return k,round(float(v[k-off]),2)
                            if ident=="A3":
                                a=p(1055,1061,np.argmax)
                                b=p(1063,1071,np.argmax)
                            elif ident=="C2":
                                a=p(227,234,np.argmin)
                                b=p(232,241,np.argmax)
                            else:
                                a=p(1256,1261,np.argmin)
                                b=p(1264,1284,np.argmax)
                            writer.writerow((label,ident,t,shift,sigma,*a,*b))
if __name__=="__main__":
    main(*sys.argv[1:])
