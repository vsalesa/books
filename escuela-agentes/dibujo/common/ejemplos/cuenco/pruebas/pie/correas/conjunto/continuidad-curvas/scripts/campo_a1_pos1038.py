"""Replace, rather than duplicate, A1's old edge. Numerical field only."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import ease, lum, registered

XS=np.arange(1013,1034)
YS=np.arange(291,311)
TARGET=(YS[:-1]>=295)&(YS[:-1]<301)
OLD=(YS[:-1]>=301)&(YS[:-1]<305)
KNOWN=np.isin(XS,[1018,1019,1020,1021,1022,1023,1026,1027,1028])

def normalized(v):
    den=v.sum(axis=0)
    return np.divide(v,den,out=np.zeros_like(v),where=den>0)

def fit(r,b):
    rr,bb=[np.diff(gaussian_filter(v,.65),axis=0) for v in (r,b)]
    add=np.maximum(rr-bb,0)*TARGET[:,None]
    remove=np.maximum(bb-rr,0)*OLD[:,None]
    work=np.minimum(add.sum(axis=0),remove.sum(axis=0))
    # Do not place detail at the unsupported stations. Taper only into
    # supported neighbors, leaving the two uncertain sections unchanged.
    weight=ease(np.minimum(np.abs(XS[:,None]-XS[~KNOWN]).min(axis=1)/3,1))*KNOWN
    d=np.vstack((np.zeros(XS.size),np.cumsum(normalized(add)-normalized(remove),axis=0)))
    d*=work*weight
    d[YS>=305]=0
    d[YS<=295]=0
    return d

def bounded(r,b,raw):
    basis=[raw*(XS==x)[None,:] for x in XS[KNOWN]]
    S=(.8,1.4)
    def forward(v):
        return np.concatenate([np.diff(gaussian_filter(v,s),axis=0)[TARGET|OLD][:,KNOWN&(XS%2==0)].ravel() for s in S])
    matrix=np.column_stack([forward(v) for v in basis])
    offset=forward(b-r)
    design=np.column_stack([np.concatenate([np.diff(gaussian_filter(v,s),axis=1).ravel() for s in (.65,.8,1.4,1.65)]) for v in basis])
    caps=np.concatenate([np.full_like(raw[:,:-1],np.quantile(abs(np.diff(gaussian_filter(r,s),axis=1)),.9)).ravel() for s in (.65,.8,1.4,1.65)])
    def fun(a):
        e=matrix@a+offset
        return float(np.mean(e**2))
    def jac(a):
        return 2*matrix.T@(matrix@a+offset)/offset.size
    result=minimize(fun,np.zeros(len(basis)),jac=jac,method="SLSQP",
                    bounds=[(0,1)]*len(basis),constraints=[LinearConstraint(design,-caps,caps)],
                    options={"ftol":1e-8,"maxiter":200})
    if not result.success or np.max(abs(design@result.x)-caps)>1e-6:
        raise RuntimeError(result.message)
    return np.tensordot(result.x,basis,axes=1)

def run(original,retained,report):
    window=np.ix_(YS-175,XS-876)
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)[window]
    r,b=lum(registered(original))[window],lum(rgb)
    delta=bounded(r,b,fit(r,b))
    assert not fit(b,b).any()
    assert not delta[:,~KNOWN].any() and not delta[YS>=305].any()
    v=rgb+delta[:,:,None]
    assert 0<=v.min() and v.max()<=255
    v=lum(np.rint(v))
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sigma","stations","new_side_base","new_side_model","old_side_base","old_side_model",
                    "along_cap_ref","along_peak_model"))
        for s in (.65,.8,1.4,1.65):
            rr,bb,pp=[np.diff(gaussian_filter(i,s),axis=0) for i in (r,b,v)]
            cap=np.quantile(abs(np.diff(gaussian_filter(r,s),axis=1)),.9)
            peak=np.max(abs(np.diff(gaussian_filter(delta,s),axis=1)))
            for group,xx in (("fit",KNOWN&(XS%2==0)),("held",KNOWN&(XS%2!=0)),("uncertain",np.isin(XS,[1024,1025])),("rim",(XS<1018)|(XS>1028))):
                vals=[np.mean((i-rr)[np.ix_(m,xx)]**2)**.5 for m in (TARGET,OLD) for i in (bb,pp)]
                w.writerow((s,group,*np.round([*vals,cap,peak],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
