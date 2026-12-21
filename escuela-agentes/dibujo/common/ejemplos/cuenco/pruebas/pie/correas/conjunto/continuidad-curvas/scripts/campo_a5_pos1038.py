"""Continue the A5 relief as a band, not a moving isolated bright peak."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import ease, lum, registered

XS=np.arange(1125,1147)
YS=np.arange(362,377)
X,Y=np.meshgrid(XS,YS)
SUPPORT=(X>1128)&(X<1143)&(Y>365)&(Y<373)
TRAIN=np.isin(YS,[366,368,370,372])
HOLD=np.isin(YS,[367,369,371])
BAND=(XS[:-1]>=1131)&(XS[:-1]<=1140)
EXIT=YS>=373

def dx(a,s):
    return np.diff(gaussian_filter(a,s),axis=1)

def solve(r,b):
    if np.array_equal(r,b):
        return np.zeros_like(b)
    shapes=np.stack([ease(1-abs(X-x)/4)*ease(1-abs(Y-y)/2.8)*SUPPORT
                     for x in (1130,1133,1136,1139,1142) for y in (367,369,371)])
    def features(v):
        return np.concatenate([dx(v,s)[np.ix_(TRAIN,BAND)].ravel() for s in (.8,1.4)])
    W=np.column_stack([features(v) for v in shapes])
    offset=features(b-r)
    def fun(a):
        e=W@a+offset
        return float(np.mean(e**2)+.003*a@a)
    def jac(a):
        e=W@a+offset
        return 2*W.T@e/e.size+.006*a
    G=np.column_stack([np.diff(v,axis=0).ravel() for v in shapes])
    cap=float(np.quantile(abs(np.diff(gaussian_filter(r,.8),axis=0)[4:10,4:17]),.9))
    res=minimize(fun,np.zeros(len(shapes)),jac=jac,method="SLSQP",
                 bounds=[(-24,24)]*len(shapes),constraints=[LinearConstraint(G,-cap,cap)],
                 options={"maxiter":200,"ftol":1e-8})
    if not res.success or np.max(abs(G@res.x))>cap+1e-6:
        raise RuntimeError(res.message)
    return np.tensordot(res.x,shapes,axes=1)

def run(original,retained,report):
    window=np.ix_(YS-175,XS-876)
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)[window]
    b=lum(rgb); r=lum(registered(original))[window]
    u=solve(r,b)
    assert not solve(b,b).any()
    assert not u[~SUPPORT].any() and not u[EXIT].any()
    p=rgb+u[:,:,None]
    assert p.min()>=0 and p.max()<=255
    v=lum(np.rint(p))
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sigma","rows","shoulder_992","shoulder_model","exit_error_992","exit_error_model","max_raw_delta"))
        for s in (.65,.8,1.4,1.65):
            rr,bb,vv=[dx(i,s) for i in (r,b,v)]
            for k,yy in (("train",TRAIN),("held",HOLD)):
                vals=[np.mean((i-rr)[np.ix_(m,BAND)]**2)**.5 for m in (yy,EXIT) for i in (bb,vv)]
                w.writerow((s,k,*np.round([*vals,np.max(abs(u))],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
