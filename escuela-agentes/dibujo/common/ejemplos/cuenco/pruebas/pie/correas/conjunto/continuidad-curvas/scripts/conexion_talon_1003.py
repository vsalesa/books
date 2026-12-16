"""Diagnostic-only: python conexion_talon_1003.py ORIGINAL 999 1002 1003 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

def run(original,base,control,trial,out):
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","id","y","dy","sigma","early_delta","contact_delta",
                         "entry_to_total","center_x","center_gradient"))
        for label, im in (("original",read_ref(original)),("999",Image.open(base)),
                          ("1002",Image.open(control)),("1003",Image.open(trial))):
            assert im.size==(434,259)
            src=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0.7,1.0,1.4):
                z=gaussian_filter(src,sigma)
                gx=np.gradient(z,axis=1)
                for ident,ys in (("D4",(328,330,332,334)),("D5",(264,266,268,270,272,274))):
                    for y in ys:
                        for dy in (-1,0,1):
                            v=z[y+dy-175];g=gx[y+dy-175]
                            def value(x):
                                return float(np.median(v[x-877:x-874]))
                            if ident=="D4":
                                a,b,c=map(value,(1254,1258,1263))
                                lo,hi,mode=1253,1265,np.argmax
                                short=b-a; long=c-b
                            else:
                                a,b,c=map(value,(1255,1262,1269))
                                lo,hi,mode=1262,1270,np.argmin
                                short=a-b;long=b-c
                            at=lo+int(mode(g[lo-876:hi+1-876]))
                            total=short+long
                            writer.writerow((label,ident,y,dy,sigma,round(short,2),
                                round(long,2),round(short/total,3) if total>5 else "",
                                at,round(float(g[at-876]),2)))
if __name__=="__main__":
    run(*sys.argv[1:])
