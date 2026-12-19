"""Normal profiles of the B entry and C4 exit, in registered crop coordinates."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import registered,lum

def run(original,study,out):
    inputs={'original':registered(original),'992':np.asarray(Image.open(study).convert('RGB'),float)}
    windows=[('A2-B','vertical',[1098,1101,1104,1107,1110,1113,1119,1125,1131,1134,1137],282,309),
             ('C4-salida','horizontal',[218,221,224,227,230,233,236],1245,1275)]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','normal','station','source','sigma','coordinate','luminance','step'])
        for zone,axis,stations,lo,hi in windows:
            for station in stations:
                for name,im in inputs.items():
                    a=lum(im)
                    p=a[lo-175:hi+1-175,station-876] if axis=='vertical' else a[station-175,lo-876:hi+1-876]
                    for s in [.6,1.0,1.4]:
                        q=gaussian_filter1d(p,s)
                        bounds = {1104:(294,303),1107:(299,307),1131:(293,298),230:(1258,1264),233:(1258,1264)}
                        for i,v in enumerate(q[:-1]):
                            if station not in bounds or not bounds[station][0]<=lo+i+.5<=bounds[station][1]: continue
                            w.writerow([zone,axis,station,name,s,lo+i+.5,round(v,3),round(q[i+1]-v,3)])

if __name__=='__main__':run(*sys.argv[1:])
