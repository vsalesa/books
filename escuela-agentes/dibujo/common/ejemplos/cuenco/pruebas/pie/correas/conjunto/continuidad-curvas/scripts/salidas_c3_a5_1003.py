"""Diagnostic-only: python salidas_c3_a5_1003.py ORIGINAL 999 1003 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

def run(original,base,trial,out):
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","id","y","dy","sigma","center_x","center_value",
                         "left_x","left_gradient","right_x","right_gradient"))
        for label, im in (("original",read_ref(original)),("999",Image.open(base)),
                          ("1003",Image.open(trial))):
            assert im.size==(434,259)
            raster=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0.7,1,1.4):
                z=gaussian_filter(raster,sigma)
                gx=np.gradient(z,axis=1)
                for dy in (-1,0,1):
                    for key,ranges in (("C3",(236,238,240,242,244,246,248,250)),
                                       ("A5",(388,390,392,394,396,398))):
                        for y in ranges:
                            row=z[y+dy-175];g=gx[y+dy-175]
                            def p(v,lo,hi,mode):
                                x=lo+int(mode(v[lo-876:hi+1-876]))
                                return x,round(float(v[x-876]),2)
                            if key=="C3":
                                k=p(row,1228,1237,np.argmax)
                                a=p(g,k[0]-5,k[0]-1,np.argmax)
                                b=p(g,k[0]+1,k[0]+5,np.argmin)
                            else:
                                k=p(row,1065,1072,np.argmin)
                                a=p(g,1061,1067,np.argmin)
                                b=p(g,1070,1076,np.argmax)
                            writer.writerow((label,key,y,dy,sigma,*k,*a,*b))
if __name__=="__main__":
    run(*sys.argv[1:])
