"""Diagnostic-only: python caras_a2_b4_1004.py ORIGINAL 999 1003 1004 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref
A=((1050,243),(1054,244),(1058,247),(1062,248),(1066,251),(1070,253))
B=((1192,350),(1196,350),(1200,349),(1204,348),(1208,348),(1212,347))

def run(original,base,control,trial,out):
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","id","x","dx","sigma","cut_y","cut_gradient",
                         "face_before","face_after","receiver","receiver_minus_face"))
        for label, im in (("original",read_ref(original)),("999",Image.open(base)),
                          ("1003",Image.open(control)),("1004",Image.open(trial))):
            assert im.size==(434,259)
            src=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0.7,1.,1.4):
                z=gaussian_filter(src,sigma)
                gy=np.gradient(z,axis=0)
                for ident,stations in (("A2",A),("B4",B)):
                    for x,y in stations:
                        for dx in (-1,0,1):
                            v=z[:,x+dx-876];g=gy[:,x+dx-876]
                            def value(lo,hi):
                                return float(np.median(v[y+lo-175:y+hi+1-175]))
                            if ident=="A2":
                                lo,hi,mode=-3,4,np.argmin
                                a,b,c=value(-4,-2),value(2,5),value(9,12)
                            else:
                                lo,hi,mode=-3,1,np.argmax
                                a,b,c=value(-5,-3),value(1,3),value(4,6)
                            i=y+lo+int(mode(g[y+lo-175:y+hi+1-175]))
                            writer.writerow((label,ident,x,dx,sigma,i,round(float(g[i-175]),2),
                                             round(a,2),round(b,2),round(c,2),round(c-b,2)))
if __name__=="__main__":
    run(*sys.argv[1:])
