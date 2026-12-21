"""Audit contiguous lateral anchor pairs for A4 without modifying the retained image."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

def run(original,retained,out,summary):
    r,b=[im[337-175:348-175,1094-876:1137-876] for im in
         (registered(original),np.asarray(Image.open(retained).convert("RGB"),float))]
    xx=np.arange(1094,1137)
    ee=xx[:-1]+.5
    maxima={}
    with open(out,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("left","right","sigma","y","channel","necessary_ratio",
                    "left_local_slope_error","right_local_slope_error","ref_face_gap","retained_face_gap"))
        for sigma in (.65,.8,1.4,1.65):
            for chan in ("L","R-G","R-B"):
                signals=[lum(im) if chan=="L" else im[:,:,0]-im[:,:,1 if chan=="R-G" else 2] for im in (r,b)]
                rf,bf=[gaussian_filter1d(v,sigma,axis=1) for v in signals]
                for iy in range(2,10):
                    fixed=bf[iy]
                    src=rf[iy]
                    gs=np.diff(src); gb=np.diff(fixed)
                    t=(ee>=1117)&(ee<=1122)
                    for left in (1103,1104,1105,1106,1107):
                        lc=(ee>left-2)&(ee<left+2)
                        for right in (1125,1126,1127,1128,1129):
                            rc=(ee>right-2)&(ee<right+2)
                            other=(ee>left)&(ee<right)&~t
                            residual=(fixed[right-xx[0]]-fixed[left-xx[0]])-gs[t].sum()
                            cap=other.sum()*np.quantile(np.abs(gs[other]),.9)
                            ratio=abs(residual)/max(cap,1e-10)
                            stats=np.array((
                                ratio,np.sqrt(np.mean((gb[lc]-gs[lc])**2)),
                                np.sqrt(np.mean((gb[rc]-gs[rc])**2)),
                                src[right-xx[0]]-src[left-xx[0]],
                                fixed[right-xx[0]]-fixed[left-xx[0]]))
                            w.writerow((left,right,sigma,337+iy,chan,*np.round(stats,4)))
                            key=(left,right,chan)
                            maxima[key]=np.maximum(maxima.get(key,np.zeros(3)),stats[:3])
    with open(summary,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("left","right","channel","max_necessary_ratio","max_left_slope_error","max_right_slope_error"))
        for key in sorted(maxima):
            w.writerow((*key,*np.round(maxima[key],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
