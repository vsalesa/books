"""Prepare and audit a conservative B4 correction field; no image output."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import lum, registered

XS=np.arange(1205,1218)
YS=np.arange(339,361)
COLS=(XS>=1207)&(XS<=1215)
FALL=(YS[:-1]>=351)&(YS[:-1]<=355)
RISE=(YS[:-1]>=343)&(YS[:-1]<351)

def prototypes(r,b):
    rr,bb=[np.diff(gaussian_filter(im,(.65,.65)),axis=0) for im in (r,b)]
    a=np.maximum(rr-bb,0)*RISE[:,None]*(rr>0)
    d=np.maximum(bb-rr,0)*FALL[:,None]*(rr<0)
    scale=np.minimum(a.sum(axis=0),d.sum(axis=0))
    na=np.divide(a,a.sum(axis=0),out=np.zeros_like(a),where=a.sum(axis=0)>0)
    nd=np.divide(d,d.sum(axis=0),out=np.zeros_like(d),where=d.sum(axis=0)>0)
    out=np.vstack((np.zeros(XS.size),np.cumsum((na-nd)*scale,axis=0)))
    out[(YS<=343)|(YS>=356),:]=0
    return out*COLS

def solve(r,b):
    shapes=prototypes(r,b)[:,COLS]
    def make(a):
        u=np.zeros_like(b)
        u[:,COLS]=shapes*a
        return u
    # Match the descending slope; fit only even-numbered columns.
    select=COLS&(XS%2==0)
    def observed(v):
        return np.concatenate([np.diff(gaussian_filter(v,(s,s)),axis=0)[np.ix_(FALL,select)].ravel()
                               for s in (.8,1.4)])
    eye=np.eye(COLS.sum())
    D=np.column_stack([np.r_[observed(make(v)),np.sqrt(.7)*np.diff(np.r_[0,v,0])]
                       for v in eye])
    offset=np.r_[observed(b-r),np.zeros(COLS.sum()+1)]
    def loss(a):
        err=D@a+offset
        return float(err@err)/err.size
    def jac(a):
        err=D@a+offset
        return 2*D.T@err/err.size
    # Use the actual reference variation along the shoulder (not the deep contact)
    # to bound the maximum EDIT-induced x-step, including both entry/exit collars.
    ref_dx=np.diff(gaussian_filter(r,(.8,.8)),axis=1)
    cap=float(np.quantile(np.abs(ref_dx[np.ix_((YS>=344)&(YS<=355),(XS[:-1]>=1206)&(XS[:-1]<=1215))]),.9))
    A=np.stack([np.diff(make(v),axis=1).ravel() for v in np.eye(COLS.sum())],axis=1)
    keep=np.any(abs(A)>1e-10,axis=1)
    if not keep.any():
        return np.zeros_like(b),cap
    opt=minimize(loss,np.zeros(COLS.sum()),bounds=[(0,1)]*COLS.sum(),method="SLSQP",jac=jac,
                 constraints=[LinearConstraint(A[keep],-cap,cap)],
                 options={"maxiter":200,"ftol":1e-8})
    field=make(opt.x)
    if not opt.success or np.max(abs(np.diff(field,axis=1)))>cap+1e-6:
        raise RuntimeError(opt.message)
    assert not field[YS>=356].any() and not field[:,~COLS].any()
    return field,cap

def run(original,retained,report):
    window=np.ix_(YS-175,XS-876)
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)[window]
    r,b=lum(registered(original))[window],lum(rgb)
    control,_=solve(b,b)
    assert not control.any()
    field,cap=solve(r,b)
    rgb_check=rgb+field[:,:,None]
    assert 0<=rgb_check.min() and rgb_check.max()<=255
    assert np.array_equal(rgb_check[YS>=356],rgb[YS>=356])
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sigma","x_group","fall_rmse_992","fall_rmse_model","reference_cap","field_max_x_step","field_peak"))
        for s in (.65,.8,1.4,1.65):
            rr,bb,pp=[np.diff(gaussian_filter(v,(s,s)),axis=0) for v in (r,b,b+field)]
            for name,xx in (("train",COLS&(XS%2==0)),("held",COLS&(XS%2==1)),("seams",~COLS)):
                rms=lambda v: np.mean((v-rr)[np.ix_(FALL,xx)]**2)**.5
                w.writerow((s,name,*np.round([rms(bb),rms(pp),cap,
                    np.max(np.abs(np.diff(field,axis=1))),np.max(np.abs(field))],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
