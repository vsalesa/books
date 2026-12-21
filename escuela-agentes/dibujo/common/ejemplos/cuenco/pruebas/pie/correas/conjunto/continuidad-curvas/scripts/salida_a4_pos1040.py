"""Fit only the new A4 exit seam; keep previous good central rows and exit fixed."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import lsq_linear
from lote_planos_1015 import ease,lum,registered

Y,X=np.arange(340,355),np.arange(1106,1126)
NY,NX=np.meshgrid(Y,X,indexing="ij")
ACTIVE=(NY>=348)&(NY<350)&(NX>=1110)&(NX<1122)
FIT=(.7,1.35)
CHECK=(.55,1.05,1.85)

def fit(ref,rgb):
    shapes=np.stack([ease(1-abs(NY-y)/2)*ease(1-abs(NX-x)/2.5)*ACTIVE
                     for y in (348,349) for x in range(1110,1122,2)])
    def features(v):
        parts=[]
        for s in FIT:
            z=gaussian_filter(v,s)
            dy=np.diff(z,axis=0)
            dx=np.diff(z,axis=1)
            parts.extend((dy[np.ix_((Y[:-1]>=346)&(Y[:-1]<=351),(X>=1110)&(X<1122))].ravel(),
                          dx[np.ix_((Y>=345)&(Y<=348),(X[:-1]>=1116)&(X[:-1]<=1122))].ravel()*1.25))
        return np.concatenate(parts)
    D=np.column_stack([features(v) for v in shapes])
    z=features(lum(rgb)-ref)
    res=lsq_linear(np.vstack([D,.36*np.eye(len(shapes))]),-np.r_[z,np.zeros(len(shapes))],
                   bounds=(-34,34),method="bvls",tol=1e-8)
    assert res.success
    d=np.tensordot(res.x,shapes,axes=1)
    assert not d[~ACTIVE].any()
    return d

def run(original,trial,out):
    roi=np.ix_(Y-175,X-876)
    r=lum(registered(original))[roi]
    rgb=np.asarray(Image.open(trial).convert("RGB"),float)[roi]
    d=fit(r,rgb)
    q=rgb+d[:,:,None]
    assert 0<=q.min() and q.max()<=255
    p=np.rint(q)
    assert np.array_equal(p[~ACTIVE],rgb[~ACTIVE])
    with open(out,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("sigma","measure","ref","trial1040","proposed"))
        for s in CHECK:
            profiles=[gaussian_filter(v,s) for v in (r,lum(rgb),lum(p))]
            dd=[np.diff(v,axis=0) for v in profiles]
            w.writerow((s,"seam x1114 y349.5",*[round(v[349-Y[0],1114-X[0]],4) for v in dd]))
            m=np.ix_((Y[:-1]>=347)&(Y[:-1]<351),(X>=1110)&(X<1122))
            w.writerow((s,"longitudinal rmse",0,*[round(np.mean((v-dd[0])[m]**2)**.5,4) for v in dd[1:]]))
            n=np.arange(1112,1123)
            for y in (346,347,348,349):
                g=[np.diff(v[y-Y[0],n-X[0]]) for v in profiles]
                w.writerow((s,f"normal peak y{y}",*[n[np.argmax(v)]+.5 for v in g]))
if __name__=="__main__":
    run(*sys.argv[1:])
