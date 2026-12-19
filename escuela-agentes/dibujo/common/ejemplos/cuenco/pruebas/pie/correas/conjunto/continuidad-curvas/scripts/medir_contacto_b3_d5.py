"""Measure remote B3 contact and upper margin of the D5 smear."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import registered,lum

def run(original,study,out):
    inputs={'original':registered(original),'992':np.asarray(Image.open(study).convert('RGB'),float)}
    windows=[('B3',[1170,1173,1176,1182],340,373,[(356,360),(365,369)]),
             ('D5',[1254,1257,1260,1263],254,276,[(257,260),(262,268)])]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','x','source','sigma','y','value','step'])
        for zone,stations,lo,hi,keep in windows:
            for x in stations:
                for name,im in inputs.items():
                    p=lum(im[lo-175:hi+1-175,x-876])
                    for s in [.6,1.0,1.4]:
                        q=gaussian_filter1d(p,s)
                        for i,v in enumerate(np.diff(q)):
                            y=lo+i+.5
                            if any(a<=y<=b for a,b in keep):
                                w.writerow([zone,x,name,s,y,round((q[i]+q[i+1])/2,3),round(v,3)])
if __name__=='__main__':run(*sys.argv[1:])
