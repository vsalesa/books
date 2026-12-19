"""Audit the retained edge carrier and seams without making a new drawing."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from lote_planos_1015 import registered,lum

def run(original,retained,trial,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    study=np.array(Image.open(trial).convert('RGB'),float)
    ref=registered(original)
    low=gaussian_filter(lum(base),.8)
    residual=lum(base)-low
    fields={'original':lum(ref),'retained':lum(base),'trial':lum(study),'trial_minus_residual':lum(study)-residual,'retained_residual':residual}
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','axis','station','signal','sigma','window','extreme','coordinate','step'])
        cases=[('A1',0,list(range(1019,1038,3)),293,313,[(297,300,'max'),(301,307,'max')]),
               ('A4',1,list(range(338,345)),1107,1126,[(1119,1122,'max'),(1110,1117,'max'),(1110,1117,'min')]),
               ('A5',1,[366,369,372,375,378,381],1124,1150,[(1127,1129,'min'),(1141,1145,'max')])]
        for zone,axis,ks,lo,hi,windows in cases:
            coords=np.arange(lo,hi)+.5
            for k in ks:
                for name,plane in fields.items():
                    p=plane[lo-175:hi+1-175,k-876] if axis==0 else plane[k-175,lo-876:hi+1-876]
                    for sigma in [.6,1.0,1.4]:
                        a=np.diff(gaussian_filter1d(p,sigma))
                        for left,right,kind in windows:
                            idx=np.flatnonzero((coords>=left)&(coords<=right))
                            i=idx[(np.argmax if kind=='max' else np.argmin)(a[idx])]
                            w.writerow([zone,axis,k,name,sigma,f'{left}:{right}',kind,coords[i],round(a[i],3)])
if __name__=='__main__':run(*sys.argv[1:])
