"""Measure registered, signed gradient candidates; no image editing."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

TRACKS={
 'A1':('x',(1018,1020,1022,1024,1026,1028),(294,306),1),
 'A2+':('y',(299,301,302,303,305),(1097,1107),1),
 'A2-':('y',(299,301,302,303,305),(1105,1113),-1),
 'A4':('y',(337,339,341,342,344,346),(1108,1124),1),
 'C4':('y',(185,187,189,191,195,199),(1255,1267),-1),
 'D1':('y',(241,243,245,247,249,251,253),(1266,1292),1),
 'D3':('y',(279,281,283,285,287,289,291),(1268,1285),-1),
 'D5':('y',(251,255,259,263,267),(1259,1272),-1),
}

def derivative(a,axis,station,lo,hi,sigma):
    p=np.arange(lo-5,hi+7)
    if axis=='x':
        v=np.median(a[p-175,station-877:station-874],axis=1)
    else:
        v=np.median(a[station-176:station-173,p-876],axis=0)
    return np.diff(gaussian_filter1d(v,sigma))[5:hi-lo+6]

def run(original,retained,out):
    inputs=(lum(registered(original)),lum(np.asarray(Image.open(retained).convert('RGB'),float)))
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['id','axis','station','sigma','ref_peak','ref_gradient','992_peak','992_gradient','delta','candidate_anchor'])
        for key,(axis,stations,(lo,hi),sign) in TRACKS.items():
            for station in stations:
                for s in (.8,1.4):
                    amplitudes=[derivative(a,axis,station,lo,hi,s) for a in inputs]
                    i,j=[int(np.argmax(sign*v)) for v in amplitudes]
                    r,b=amplitudes[0][i],amplitudes[1][j]
                    valid=0<i<hi-lo and 0<j<hi-lo and min(sign*r,sign*b)>=3
                    w.writerow([key,axis,station,s,lo+i+.5,f'{r:.3f}',lo+j+.5,f'{b:.3f}',i-j,int(valid)])
if __name__=='__main__':run(*sys.argv[1:])
