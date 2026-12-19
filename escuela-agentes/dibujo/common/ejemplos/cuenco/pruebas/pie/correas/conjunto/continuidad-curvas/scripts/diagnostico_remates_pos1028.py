"""Measure B2's diagonal exit and the inner face of lower D1."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from lote_planos_1015 import lum, registered

SPECS=[('B2','y',range(318,338,2),1208,1233),
       ('D1','y',range(278,293,2),1275,1294)]
def main(original, retained, output):
    images=[('original',lum(registered(original))),
            ('992',lum(np.asarray(Image.open(retained).convert("RGB"),float)))]
    with open(output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['id','y','image','x','gradient'])
        for key,_,stations,lo,hi in SPECS:
            for y in stations:
                for name,img in images:
                    row=img[y-176:y-173,:].mean(axis=0)
                    d=np.diff(gaussian_filter1d(row,.9)[lo-876:hi-875])
                    for p in find_peaks(abs(d),prominence=2.5)[0]:
                        writer.writerow([key,y,name,lo+p+.5,round(float(d[p]),2)])

if __name__ == '__main__':
    main(*sys.argv[1:])
