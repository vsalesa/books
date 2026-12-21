"""Numerical A4 feasibility with fixed upper/lower rows; no drawing output."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum, registered

XS=np.arange(1098,1136)
YS=np.arange(330,356)
RIM=(334,350)
ANCHORS=(1104,1129)

def analyze(ref,base):
    """Output necessary conditions; preserve lateral anchors and both fixed rows."""
    l,h=np.searchsorted(XS,ANCHORS)
    a,z=np.searchsorted(YS,RIM)
    x=XS[l:h+1]
    u=(x-x[0])/(x[-1]-x[0])
    for name in ("L","R-G","R-B"):
        signals=[lum(im) if name=="L" else im[:,:,0]-im[:,:,1 if name=="R-G" else 2] for im in (ref,base)]
        for s in (.65,.8,1.4,1.65):
            rr,bb=[gaussian_filter(v,s) for v in signals]
            r=rr[:,l:h+1]
            b=bb[:,l:h+1]
            # Adapt reference tone to the two retained sides, not by an arbitrary gain.
            v=r+(b-r)[:,[0]]*(1-u)+(b-r)[:,[-1]]*u
            assert np.allclose(v[:,[0,-1]],b[:,[0,-1]])
            residual=b-r
            yy=np.arange(a,z)
            # Measure available normal model error on the actual material collars.
            # Excluding the strong seam avoids giving that unrelated jump to the join.
            ds=np.diff(residual,axis=0)[yy]
            collars=np.r_[0:4,-4:0]
            allowance=np.quantile(abs(ds[:,collars]),.9)
            # Necessary signed vertical compatibility: summing the allowed individual gradient
            # errors between the immutable row and the desired row bounds the net error.
            for y in range(339,347):
                i=int(np.searchsorted(YS,y))
                for cx in range(1113,1118):
                    j=cx-x[0]
                    target=v[i,j]-r[i,j]
                    top=abs(target-residual[a,j])/(i-a)
                    bottom=abs(target-residual[z,j])/(z-i)
                    yield (name,s,y,cx,*np.round([allowance,top,bottom,
                                                 v[i,j]-b[i,j]],4))

def run(original,retained,out):
    bb=np.asarray(Image.open(retained).convert("RGB"),float)
    rr=registered(original)
    views=[im[np.ix_(YS-175,XS-876)] for im in (rr,bb)]
    with open(out,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("channel","sigma","y","x","collar_p90","top_required_mean","bottom_required_mean","target_change"))
        w.writerows(analyze(*views))

def self_test():
    yy,xx=np.meshgrid(YS,XS,indexing="ij")
    p=np.repeat((20+xx*.1+yy*.15)[...,None],3,axis=-1)
    assert all(max(abs(np.array(row[4:])))==0 for row in analyze(p,p))
    with_ridge=p+35*np.exp(-((xx-1115)/2.0)**2)[...,None]
    assert any(row[5]>row[4] and row[6]>row[4] for row in analyze(p,with_ridge) if row[0]=="L")
if __name__=="__main__":
    self_test()
    run(*sys.argv[1:])
