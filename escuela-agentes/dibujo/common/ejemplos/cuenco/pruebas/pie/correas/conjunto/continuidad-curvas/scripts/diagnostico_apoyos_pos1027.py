"""Probe strap-to-sole contacts without moving or touching pixels."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from lote_planos_1015 import lum, registered

STATIONS = {'A5': (range(1099,1125,3), 365, 391), 'B4': (range(1184,1218,3), 331, 365)}

def main(original, retained, output):
    images = [('original',lum(registered(original))),
              ('992',lum(np.asarray(Image.open(retained).convert("RGB"),float)))]
    with open(output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['id','x','image','y','slope'])
        for key,(stations,y0,y1) in STATIONS.items():
            for x in stations:
                for name,img in images:
                    profile=gaussian_filter1d(img[:,x-877:x-874].mean(axis=1),0.9)
                    d=np.diff(profile[y0-175:y1-174])
                    peaks=sorted(find_peaks(abs(d),prominence=2)[0])
                    for p in peaks:
                        writer.writerow([key,x,name,y0+p+.5,round(float(d[p]),2)])
if __name__ == '__main__':
    main(*sys.argv[1:])
