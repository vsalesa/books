"""Diagnostic-only: python empalmes_b_1003.py ORIGINAL 999 1003 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

STATIONS={"B1":((1117,308),(1121,310),(1125,311),(1129,313),(1133,314)),
          "B4":((1203,348),(1206,348),(1209,347),(1212,346),(1215,345))}

def main(original,base,trial,out):
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","id","x","dx","sigma","cut1_y","cut1_g","cut2_y","cut2_g",
                         "cut3_y","cut3_g","seam_gx"))
        for label,im in (("original",read_ref(original)),("999",Image.open(base)),
                         ("1003",Image.open(trial))):
            assert im.size==(434,259)
            src=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0.7,1.0,1.4):
                z=gaussian_filter(src,sigma)
                gx=np.gradient(z,axis=1)
                gy=np.gradient(z,axis=0)
                for ident,stations in STATIONS.items():
                    for x,y in stations:
                        for dx in (-1,0,1):
                            v=gy[:,x+dx-876]
                            def p(a,b,mode):
                                a+=y;b+=y;k=a+int(mode(v[a-175:b+1-175]))
                                return k,round(float(v[k-175]),2)
                            if ident=="B1":
                                a=p(-7,1,np.argmin)
                                b=p(2,9,np.argmax)
                                c=p(2,5,np.argmin)
                                h=gx[y-6-175:y-1-175,x+dx-876]
                            else:
                                a=p(-3,1,np.argmax)
                                b=p(2,6,np.argmin)
                                c=p(3,8,np.argmax)
                                h=gx[y-2-175:y+5-175,x+dx-876]
                            writer.writerow((label,ident,x,dx,sigma,*a,*b,*c,
                                             round(float(np.max(np.abs(h))),2)))
if __name__=="__main__":
    main(*sys.argv[1:])
