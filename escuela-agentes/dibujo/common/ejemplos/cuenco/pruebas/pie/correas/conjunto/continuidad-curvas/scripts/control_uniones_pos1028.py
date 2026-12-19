"""Audit the location of both sides of the failed joins without rendering."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

# y windows deliberately distinguish the contour from the changes measured in 1028.
CHECKS = [
    ('A1_drop',range(1016,1035,3),287,298,'min'),
    ('A1_recovery',range(1016,1035,3),295,305,'max'),
    ('D4_entry',range(1254,1271,4),326,331,'max'),
    ('D4_late',range(1254,1271,4),333,343,'max'),
]

def main(original, retained, candidate, output):
    images=[('original',lum(registered(original)))]
    for name,p in [('992',retained),('1028',candidate)]:
        images.append((name,lum(np.asarray(Image.open(p).convert("RGB"),float))))
    with open(output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['id','x','image','sigma','y','slope'])
        for key,xs,y0,y1,kind in CHECKS:
            for x in xs:
                for sigma in (.75,.9,1.25):
                    for name,img in images:
                        col=gaussian_filter1d(img[:,x-877:x-874].mean(axis=1),sigma)
                        d=np.diff(col[y0-175:y1-174])
                        i=int((np.argmax if kind=='max' else np.argmin)(d))
                        writer.writerow([key,x,name,sigma,y0+i+.5,round(float(d[i]),2)])

if __name__ == '__main__':
    main(*sys.argv[1:])
