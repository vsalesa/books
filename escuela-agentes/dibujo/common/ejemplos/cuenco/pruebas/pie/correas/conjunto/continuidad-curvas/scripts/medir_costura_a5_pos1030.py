"""Measure longitudinal contact gradients in A5 without making a new drawing."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'retained':np.array(Image.open(retained).convert('RGB'),float),
            'trial1030':np.array(Image.open(trial).convert('RGB'),float)}
    x=np.arange(1115,1151)+.5
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['source','y','sigma','window','min_x','min_step','max_x','max_step'])
        for name,img in inputs.items():
            a=lum(img)
            for y in range(364,378,2):
                p=a[y-175,1115-876:1152-876]
                for s in [.6,1.0,1.4]:
                    a1=np.diff(gaussian_filter1d(p,s))
                    for lo,hi in [(1124,1135),(1140,1146)]:
                        ids=np.flatnonzero((x>=lo)&(x<=hi))
                        i,j=ids[a1[ids].argmin()],ids[a1[ids].argmax()]
                        w.writerow([name,y,s,f'{lo}:{hi}',x[i],round(a1[i],3),x[j],round(a1[j],3)])
if __name__=='__main__':run(*sys.argv[1:])
