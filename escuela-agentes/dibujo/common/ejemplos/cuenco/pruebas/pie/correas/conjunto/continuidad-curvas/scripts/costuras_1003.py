"""Measure introduced seams only, no painting.
Run: python costuras_1003.py ORIGINAL 999 1003 OUTPUT.csv
Keep lote_perfiles_1001.py alongside; needs Pillow, SciPy, NumPy.
"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

STATIONS = {
    # y windows: rise through the gap, fall into existing strap
    "A2": [(1062, (257, 264), (265, 270)),
           (1065, (258, 265), (266, 273)),
           (1068, (259, 266), (268, 275)),
           (1071, (262, 268), (273, 278))],
    # rise at the seam in the upper and lower portions of the mask
    "C4": [(1267, (204, 209), (216, 221)),
           (1270, (204, 209), (216, 221)),
           (1273, (204, 209), (216, 221)),
           (1276, (204, 209), (216, 221))],
}

def main(original, base, trial, out):
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("image","id","x","dx","sigma","first_y","first_gradient",
                         "second_y","second_gradient"))
        for label, im in (("original",read_ref(original)),("999",Image.open(base)),
                          ("1003",Image.open(trial))):
            assert im.size==(434,259)
            arr=np.asarray(im.convert("L"),dtype=float)
            for sigma in (0.7,1.0,1.4):
                g=np.gradient(gaussian_filter(arr,sigma),axis=0)
                for k,stations in STATIONS.items():
                    for x,first,second in stations:
                        for dx in (-1,0,1):
                            v=g[:,x+dx-876]
                            def peak(window,mode):
                                a,b=window; i=a+int(mode(v[a-175:b+1-175]))
                                return i,round(float(v[i-175]),2)
                            writer.writerow((label,k,x,dx,sigma,*peak(first,np.argmax),
                                              *peak(second,np.argmin if k=="A2" else np.argmax)))
if __name__=="__main__":
    main(*sys.argv[1:])
