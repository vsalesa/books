"""Measure four independent prospective edits without rendering a candidate."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from lote_planos_1015 import lum, registered

EDGES = [('A1',(1016,1022,1028,1034,1040),286,310),
         ('B2',(1192,1196,1200,1204,1208),298,328),
         ('C2',(1194,1198,1202,1206,1210),219,239)]
REGIONS = [('D5_center',1247,1258,264,277),('D5_edge',1264,1272,264,277),
           ('D5_upper',1247,1258,253,261)]

def main(original, retained, output):
    images=[('original',lum(registered(original))),
            ('992',lum(np.asarray(Image.open(retained).convert("RGB"),float)))]
    with open(output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['id','image','x_or_xrange','y_or_yrange','metric','value'])
        for key,stations,lo,hi in EDGES:
            for x in stations:
                for name,img in images:
                    d=np.diff(gaussian_filter1d(img[:,x-877:x-874].mean(axis=1),.9)[lo-175:hi-174])
                    for p in find_peaks(abs(d),prominence=2.5)[0]:
                        writer.writerow([key,name,x,lo+p+.5,'slope',round(float(d[p]),2)])
        for key,x0,x1,y0,y1 in REGIONS:
            for name,img in images:
                block=img[y0-175:y1-175,x0-876:x1-876]
                for metric,value in [('median',np.median(block)),('p10',np.quantile(block,.1)),
                                     ('p90',np.quantile(block,.9))]:
                    writer.writerow([key,name,f'{x0}:{x1}',f'{y0}:{y1}',metric,round(float(value),2)])

if __name__ == '__main__':
    main(*sys.argv[1:])
