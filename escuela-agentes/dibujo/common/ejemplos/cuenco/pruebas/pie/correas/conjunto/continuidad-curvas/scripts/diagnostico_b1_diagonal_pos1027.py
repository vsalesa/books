"""Follow B1's lower contact valley along its visible diagonal."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

STATIONS = [(1116,310),(1121,311),(1126,313),(1131,315),(1136,316),
            (1141,318),(1146,321),(1151,323),(1156,326),(1161,330)]

def main(original, retained, output):
    images=[('original',lum(registered(original))),
            ('992',lum(np.asarray(Image.open(retained).convert("RGB"),float)))]
    with open(output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['x','anchor_y','image','y','luma','slope_to_next_y'])
        for x,y in STATIONS:
            for name,img in images:
                col=gaussian_filter1d(img[:,x-877:x-874].mean(axis=1),.9)
                for yy in range(y-6,y+7):
                    writer.writerow([x,y,name,yy,round(float(col[yy-175]),2),
                                     round(float(col[yy-174]-col[yy-175]),2)])
if __name__ == '__main__':
    main(*sys.argv[1:])
