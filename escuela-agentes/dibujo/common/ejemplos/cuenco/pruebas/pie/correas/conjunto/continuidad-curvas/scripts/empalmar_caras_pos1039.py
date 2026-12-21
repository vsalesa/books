"""Numerical collar fit around reconstructed faces, keeping core pixels fixed."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import lsq_linear
from lote_planos_1015 import ease, lum, registered
from caras_ancladas_pos1039 import CORE, PLANS, READ, field, gradient

def splice(k, n,a, ref,b,d,normal,along):
    n0,n1=normal; a0,a1=along
    c0,c1=CORE[k]
    free=((n[:,None]>=n0)&(n[:,None]<n1)&(a>=a0)&(a<a1)&((a<c0)|(a>=c1)))
    # Do not disturb the old boundaries of the edit, or touch protected pixels.
    initial=b+d
    def objective(z):
        parts=[]
        for s in (.8,1.4):
            q=gaussian_filter(z,s)
            ac=a[:-1]+.5
            collar=((ac>=a0-1)&(ac<=c0))|((ac>=c1-1)&(ac<=a1))
            parts.append(np.diff(q,axis=1)[np.ix_((n>=n0)&(n<n1),collar)].ravel()*2)
            parts.append(np.diff(q,axis=0)[np.ix_((n[:-1]>=n0)&(n[:-1]<n1),np.any(free,axis=0))].ravel()*.8)
        return np.concatenate(parts)
    basis=np.zeros((free.sum(),*free.shape))
    basis[:,free]=np.eye(free.sum())
    D=np.column_stack([objective(v) for v in basis])
    z=objective(lum(initial)-ref)
    weights=.4 + .25*(1-ease(np.minimum(n[:,None]-n0+1,n1-n[:,None])/3))
    D=np.vstack([D,np.diag(np.broadcast_to(weights,free.shape)[free])])
    z=np.r_[z,np.zeros(free.sum())]
    lower=np.maximum(-28,-initial[free].min(axis=1))
    upper=np.minimum(28,255-initial[free].max(axis=1))
    assert np.all(upper>lower)
    res=lsq_linear(D,-z,bounds=(lower,upper),method="bvls",tol=1e-8)
    assert res.success
    q=d.copy()
    q[free]+=res.x[:,None]
    assert np.array_equal(q[~free],d[~free])
    return q

def run(original,retained,report):
    ref=lum(registered(original))
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","sigma","scope","metric","base","model","reference"))
        for k,(axis,a_r,n_r,along,normal,landmarks,sign) in PLANS.items():
            n,a=np.arange(*n_r),np.arange(*a_r)
            roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
            r,b=ref[roi],rgb[roi]
            if axis=="y":
                r,b=r.T,b.transpose(1,0,2)
            d=field(k,n,a,b,normal,along,landmarks)
            q=b+splice(k,n,a,r,b,d,normal,along)
            assert q.min()>=-1e-7 and q.max()<=255+1e-7
            p=np.rint(q)
            normal_mid=n[:-1]+.5
            z=(normal_mid>=normal[0]+2)&(normal_mid<=normal[1]-3)
            core=(a>=CORE[k][0])&(a<CORE[k][1])
            for s in READ:
                rr,bb,pp=[gradient(v,s) for v in (r,lum(b),lum(p))]
                for station in np.flatnonzero(core):
                    peaks=[normal_mid[z][np.argmax(sign*g[z,station])] for g in (bb,pp,rr)]
                    w.writerow((k,s,a[station],"peak",*peaks))
                r2,b2,p2=[np.diff(gaussian_filter(v,s),axis=1) for v in (r,lum(b),lum(p))]
                am=a[:-1]+.5
                join=((am>=along[0]-1)&(am<along[0]+2.5))|((am>=along[1]-3.5)&(am<=along[1]))
                nmask=(n>=normal[0])&(n<normal[1])
                rmse=[np.mean((g-r2)[np.ix_(nmask,join)]**2)**.5 for g in (b2,p2)]
                w.writerow((k,s,"collar","long_rmse",*np.round(rmse,4),0))

if __name__=="__main__":
    run(*sys.argv[1:])
