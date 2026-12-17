"""Diagnostic-only. Usage: python flanco_d5_1004.py ORIGINAL 999 1004 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

def run(original, base, candidate, out):
    b = np.asarray(Image.open(base).convert("RGB"))
    c = np.asarray(Image.open(candidate).convert("RGB"))
    assert b.shape == c.shape == (259,434,3)
    assert np.array_equal(b[272-175:278-175,1252-876:1273-876],
                          c[272-175:278-175,1252-876:1273-876])
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","row","dx","sigma","skin_rise","skin_to_shadow","shadow_core"))
        for label, im in (("original",read_ref(original)),("999",Image.open(base)),
                          ("1004",Image.open(candidate))):
            a=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0,0.7,1.0,1.4):
                z=gaussian_filter(a,sigma)
                for y in range(269,278):
                    v=z[y-175]
                    for dx in (-1,0,1):
                        def med(x):
                            return np.median(v[x+dx-877:x+dx-874])
                        l,m,s,k=map(med,(1255,1260,1266,1270))
                        writer.writerow((label,y,dx,sigma,round(m-l,2),round(s-m,2),round(k,2)))

if __name__=="__main__":
    run(*sys.argv[1:])
