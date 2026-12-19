"""Measure edge dominance in separate target and old-edge windows."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

# (station, last index in the target corridor, first index of the old edge).
REGIONS = {
    'A1': [(1016,300,301),(1019,299,301),(1022,299,302),
           (1025,298,302),(1028,299,303),(1031,299,303),(1034,300,304)],
    'A4': [(339,1120,1111),(340,1120,1112),(341,1120,1112),
           (342,1120,1113),(343,1120,1113),(344,1120,1114),(345,1120,1114)],
}
def main(original, retained, candidate, output):
    images=[('original',lum(registered(original)))]
    for name,p in [('992',retained),('1029',candidate)]:
        images.append((name,lum(np.asarray(Image.open(p).convert("RGB"),float))))
    with open(output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['id','station','image','sigma','expected_peak','expected_slope','old_peak','old_slope','expected_minus_old'])
        for key,stations in REGIONS.items():
            for n,target,old in stations:
                for sigma in (.75,.9,1.25):
                    for name,img in images:
                        if key=='A1':
                            line=img[:,n-877:n-874].mean(axis=1);origin=175
                            windows=[range(target-4,target+1),range(old,old+2)]
                        else:
                            line=img[n-176:n-173,:].mean(axis=0);origin=876
                            windows=[range(target-2,target+2),range(old-1,old+2)]
                        d=np.diff(gaussian_filter1d(line,sigma))
                        i,j=(max(w,key=lambda k:d[k-origin]) for w in windows)
                        a,b=d[i-origin],d[j-origin]
                        writer.writerow([key,n,name,sigma,i+.5,round(float(a),2),
                                         j+.5,round(float(b),2),round(float(a-b),2)])
if __name__ == '__main__':
    main(*sys.argv[1:])
