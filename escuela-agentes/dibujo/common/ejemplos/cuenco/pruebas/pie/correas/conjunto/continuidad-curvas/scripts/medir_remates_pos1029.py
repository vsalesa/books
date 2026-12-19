"""Measure normal luminance steps at the remote A5 contact and C2 exit."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import registered,lum

def run(original,study,out):
    inputs={'original':registered(original),'992':np.asarray(Image.open(study).convert('RGB'),float)}
    windows=[('A5',[1130,1133,1136,1139,1142],365,384),
             ('C2',[1215,1218,1221,1224,1227,1230],227,245)]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','x','source','sigma','y','step'])
        for zone,stations,lo,hi in windows:
            for x in stations:
                for name,im in inputs.items():
                    p=lum(im[lo-175:hi+1-175,x-876])
                    for s in [.6,1.0,1.4]:
                        q=gaussian_filter1d(p,s)
                        for i,v in enumerate(np.diff(q)):
                            y=lo+i+.5
                            if zone=="A5" and not (368<=y<=373 or 376<=y<=383): continue
                            if zone=="C2" and not (234<=y<=237 or 240<=y<=243): continue
                            w.writerow([zone,x,name,s,lo+i+.5,round(v,3)])
if __name__=='__main__':run(*sys.argv[1:])
