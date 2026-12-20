"""Measure reference/study profiles without equating a tonal peak with an edge."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

def run(original, retained, candidate, csv_path):
    a = [('ref',lum(registered(original)))]
    for name,p in [('992',retained),('1036',candidate)]:
        a.append((name,lum(np.asarray(Image.open(p).convert("RGB"),float))))
    with open(csv_path,'w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['y','source','sigma','inner_fall_x','inner_fall','outer_rise_x','outer_rise',
                      'ordered_gap_px','inner_window_edge','outer_window_edge'])
        for y in range(185,224,2):
            for name,img in a:
                raw=np.median(img[y-176:y-173,1247-876:1291-876],axis=0)
                for sigma in (0.8,1.4):
                    v=np.diff(gaussian_filter1d(raw,sigma))
                    xi=1254+np.argmin(v[1254-1247:1268-1247])
                    xo=1264+np.argmax(v[1264-1247:1288-1247])
                    out.writerow([y,name,sigma,xi+.5,f'{v[xi-1247]:.3f}',xo+.5,
                                  f'{v[xo-1247]:.3f}',xo-xi,xi in (1254,1267),xo in (1264,1287)])
if __name__=='__main__':
    run(*sys.argv[1:])
