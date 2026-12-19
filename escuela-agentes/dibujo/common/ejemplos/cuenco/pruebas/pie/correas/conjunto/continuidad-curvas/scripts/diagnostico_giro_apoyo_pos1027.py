"""Measure C4 inside turn separately from the outer edge, and D4 along the contact."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from lote_planos_1015 import lum, registered

RULES = [(key,axis,along,lo,hi) for key,axis,along,lo,hi in (
    ('C4_inner','y',range(194,233,3),1248,1278),
    ('C4_outer','y',range(194,233,3),1269,1290),
    ('D4_contact','x',range(1246,1287,4),316,363),
)]

def main(original, retained, output):
    images=[('original',lum(registered(original))),
            ('992',lum(np.asarray(Image.open(retained).convert("RGB"),float)))]
    with open(output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['id','axis','station','image','coordinate','gradient'])
        for key,axis,stations,lo,hi in RULES:
            for n in stations:
                for name,img in images:
                    if axis=='y':
                        col=img[n-176:n-173,:].mean(axis=0); origin=876
                    else:
                        col=img[:,n-877:n-874].mean(axis=1); origin=175
                    d=np.diff(gaussian_filter1d(col,.9)[lo-origin:hi-origin+1])
                    for p in find_peaks(abs(d),prominence=2.5)[0]:
                        writer.writerow([key,axis,n,name,lo+p+.5,round(float(d[p]),2)])

if __name__ == '__main__':
    main(*sys.argv[1:])
