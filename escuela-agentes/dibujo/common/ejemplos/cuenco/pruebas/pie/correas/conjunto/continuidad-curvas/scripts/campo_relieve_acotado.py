"""Conservative profile recovery with fixed transverse and longitudinal boundaries."""
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize

def prototypes(r,b,ys,cols,fall,rise,stop):
    rr,bb=[np.diff(gaussian_filter(im,(.65,.65)),axis=0) for im in (r,b)]
    a=np.maximum(rr-bb,0)*rise[:,None]*(rr>0)
    d=np.maximum(bb-rr,0)*fall[:,None]*(rr<0)
    scale=np.minimum(a.sum(axis=0),d.sum(axis=0))
    na=np.divide(a,a.sum(axis=0),out=np.zeros_like(a),where=a.sum(axis=0)>0)
    nd=np.divide(d,d.sum(axis=0),out=np.zeros_like(d),where=d.sum(axis=0)>0)
    out=np.vstack((np.zeros(b.shape[1]),np.cumsum((na-nd)*scale,axis=0)))
    out[ys>=stop,:]=0
    return out*cols

def solve_profile(r,b,ys,xs,cols,fall,rise,stop,cap_rows,cap_cols):
    shapes=prototypes(r,b,ys,cols,fall,rise,stop)[:,cols]
    def make(a):
        u=np.zeros_like(b)
        u[:,cols]=shapes*a
        return u
    # Match the descending slope; fit only even-numbered columns.
    select=cols&(xs%2==0)
    def observed(v):
        return np.concatenate([np.diff(gaussian_filter(v,(s,s)),axis=0)[np.ix_(fall,select)].ravel()
                               for s in (.8,1.4)])
    eye=np.eye(cols.sum())
    D=np.column_stack([np.r_[observed(make(v)),np.sqrt(.7)*np.diff(np.r_[0,v,0])]
                       for v in eye])
    offset=np.r_[observed(b-r),np.zeros(cols.sum()+1)]
    def loss(a):
        err=D@a+offset
        return float(err@err)/err.size
    def jac(a):
        err=D@a+offset
        return 2*D.T@err/err.size
    # Use the actual reference variation along the shoulder (not the deep contact)
    # to bound the maximum EDIT-induced x-step, including both entry/exit collars.
    ref_dx=np.diff(gaussian_filter(r,(.8,.8)),axis=1)
    cap=float(np.quantile(np.abs(ref_dx[np.ix_(cap_rows,cap_cols)]),.9))
    A=np.stack([np.diff(make(v),axis=1).ravel() for v in np.eye(cols.sum())],axis=1)
    keep=np.any(abs(A)>1e-10,axis=1)
    if not keep.any():
        return np.zeros_like(b),cap
    opt=minimize(loss,np.zeros(cols.sum()),bounds=[(0,1)]*cols.sum(),method="SLSQP",jac=jac,
                 constraints=[LinearConstraint(A[keep],-cap,cap)],
                 options={"maxiter":200,"ftol":1e-8})
    field=make(opt.x)
    if not opt.success or np.max(abs(np.diff(field,axis=1)))>cap+1e-6:
        raise RuntimeError(opt.message)
    assert not field[ys>=stop].any() and not field[:,~cols].any()
    return field,cap

