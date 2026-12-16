"""Diagnostic-only: python caras_conectadas_1004.py ORIGINAL 999 1003 1004 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

def run(original,base,control,trial,out):
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","id","station","offset","sigma","secondary_at","secondary_peak",
                         "positive_variation","negative_variation","peak_coherence_window"))
        for label, im in (("original",read_ref(original)),("999",Image.open(base)),
                          ("1003",Image.open(control)),("1004",Image.open(trial))):
            assert im.size==(434,259)
            src=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0.7,1.,1.4):
                z=gaussian_filter(src,sigma)
                for ident,stations in (("A3",(342,346,350,354)),("C4",(1265,1268,1271,1274))):
                    for t in stations:
                        for shift in (-1,0,1):
                            v=(z[t+shift-175,1055-876:1062-876] if ident=="A3" else
                               z[216-175:225-175,t+shift-876])
                            diff=np.diff(v)
                            i=int(np.argmax(diff))
                            position=1055+i if ident=="A3" else 216+i
                            writer.writerow((label,ident,t,shift,sigma,position,round(float(diff[i]),2),
                                             round(float(np.maximum(diff,0).sum()),2),
                                             round(float(np.maximum(-diff,0).sum()),2),
                                             int(diff[i]>=7 and 217<=position<=220) if ident=="C4" else ""))
if __name__=="__main__":
    run(*sys.argv[1:])
