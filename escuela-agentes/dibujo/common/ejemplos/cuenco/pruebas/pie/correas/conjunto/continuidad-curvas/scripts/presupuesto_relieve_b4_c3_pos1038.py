"""Cross-section fall and recovery budget. Measures only; no raster changes."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

ZONES={
    "B4":(np.arange(1207,1217),np.arange(333,366),True,(351.5,355.5),(343.5,351.5),356.5),
    "C3":(np.arange(211,218),np.arange(1234,1261),False,(1250.5,1253.5),(1244.5,1250.5),1254.5),
}

def profile(im,along,across,vertical):
    if vertical:
        return np.median(im[np.ix_(across-175,np.arange(along-1,along+2)-876)],axis=1)
    return np.median(im[np.ix_(np.arange(along-1,along+2)-175,across-876)],axis=0)

def budget(ref,base,fall,recovery):
    loss=float((ref[fall]-base[fall]).sum())
    before=ref[recovery]-base[recovery]
    # Do not manufacture a shoulder from a reference section that is falling.
    available=np.maximum(before[ref[recovery]>0],0).sum()
    return (-loss,float(available),float(max(0,-loss-available)))

def run(original,retained,out):
    r,b=map(lum,(registered(original),np.asarray(Image.open(retained).convert("RGB"),float)))
    with open(out,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","along","sigma","ref_fall_center","ref_fall_mass","base_fall_mass",
                    "required_recovery","measured_recovery_capacity","unassigned_recovery","protected_slope_rmse"))
        for k,(rows,xx,vertical,fwin,rwin,guard) in ZONES.items():
            mids=xx[:-1]+.5
            m=(mids>=fwin[0])&(mids<=fwin[1])
            recovery=(mids>=rwin[0])&(mids<rwin[1])
            protected=(mids>=guard)&(mids<=guard+4)
            assert not (m&protected).any() and not (m&recovery).any()
            for a in rows:
                for s in (.65,.8,1.4,1.65):
                    rr,bb=[np.diff(gaussian_filter1d(profile(im,a,xx,vertical),s)) for im in (r,b)]
                    values=(mids[m][np.argmin(rr[m])],rr[m].sum(),bb[m].sum(),
                            *budget(rr,bb,m,recovery),np.sqrt(np.mean((rr[protected]-bb[protected])**2)))
                    w.writerow((k,a,s,*np.round(values,4)))
if __name__=="__main__":
    assert budget(np.array([1.,-3]),np.array([0.,-1]),[1],[0])==(2.,1.,1.)
    run(*sys.argv[1:])
