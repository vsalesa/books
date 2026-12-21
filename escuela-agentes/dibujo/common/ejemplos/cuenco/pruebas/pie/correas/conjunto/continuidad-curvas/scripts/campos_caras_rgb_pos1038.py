"""Partial A4/C4 material reconstruction from light and two chroma channels."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import ease, lum, registered

PLANS={
    # Crop bounds, edit area, transverse targets, old transition, basis centers.
    "A4": ((1100,1133,332,355),(1104,1129,334,350),(1117,1122),(1110,1115),
           (1107,1111,1115,1118,1121,1125),(338,341,344,347)),
    "C4": ((1251,1273,179,204),(1255,1267,181,201),(1262,1265),(1258,1261),
           (1257,1260,1263,1265),(185,189,193,197)),
}
MATRIX=np.array([[.2126,.7152,.0722],[1,0,-1],[1,-1,0]])
INV=np.linalg.inv(MATRIX)

def info(zone):
    crop,limit,target,old,cx,cy=PLANS[zone]
    x=np.arange(crop[0],crop[1]); y=np.arange(crop[2],crop[3]); X,Y=np.meshgrid(x,y)
    lo,hi,top,bottom=limit
    allowed=(X>lo)&(X<hi)&(Y>top)&(Y<bottom)
    mids=x[:-1]+.5
    a=(mids>=target[0])&(mids<=target[1]); z=(mids>=old[0])&(mids<=old[1])
    return x,y,allowed,a,z,cx,cy

def fit(r,b,zone):
    x,y,mask,a,z,cx,cy=info(zone)
    X,Y=np.meshgrid(x,y)
    train=(y%2==0)&mask.any(axis=1)
    S=np.stack([ease(1-abs(X-u)/4)*ease(1-abs(Y-v)/4.2)*mask for v in cy for u in cx])
    def dx(v,s):
        return np.diff(gaussian_filter(v,s),axis=1)
    def observed(v):
        return np.concatenate([dx(v,s)[np.ix_(train,a|z)].ravel() for s in (.8,1.4)])
    W=np.column_stack([observed(v) for v in S])
    G=np.column_stack([np.diff(gaussian_filter(v,.8),axis=0).ravel() for v in S])
    out=[]
    for j in range(3):
        v=r[:,:,j]; q=b[:,:,j]
        err=observed(q-v)
        cap=np.quantile(abs(np.diff(gaussian_filter(v,.8),axis=0)),.9)
        def fun(t):
            e=W@t+err
            return float(np.mean(e**2)+.002*t@t)
        def jac(t):
            return 2*W.T@(W@t+err)/err.size+.004*t
        limit=(44,9,6)[j]
        opt=minimize(fun,np.zeros(len(S)),jac=jac,method="SLSQP",
                     bounds=[(-limit,limit)]*len(S),constraints=[LinearConstraint(G,-cap,cap)],
                     options={"ftol":1e-8,"maxiter":250})
        if not opt.success or np.max(abs(G@opt.x))>cap+1e-6:
            raise RuntimeError(opt.message)
        out.append(np.tensordot(opt.x,S,axes=1))
    u=np.stack(out,axis=-1)@INV.T
    assert not u[~mask].any()
    return u

def run(original,retained,report):
    R=registered(original)
    B=np.asarray(Image.open(retained).convert("RGB"),float)
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","sigma","rows","channel","target_err_992","target_err_model","old_err_992","old_err_model"))
        for k in PLANS:
            x,y,mask,a,z,*_=info(k)
            window=np.ix_(y-175,x-876)
            rgb=B[window]
            r=R[window]@MATRIX.T; b=rgb@MATRIX.T
            assert not fit(b,b,k).any()
            p=rgb+fit(r,b,k)
            assert p.min()>=0 and p.max()<=255
            p=np.rint(p)
            assert np.array_equal(p[~mask],rgb[~mask])
            for s in (.65,.8,1.4,1.65):
                rr,bb,pp=[np.diff(gaussian_filter(v,(s,s,0)),axis=1) for v in (r,b,p@MATRIX.T)]
                for name,rows in (("train",mask.any(axis=1)&(y%2==0)),("held",mask.any(axis=1)&(y%2!=0)),("seams",~mask.any(axis=1))):
                    for j,ch in enumerate(("L","R-B","R-G")):
                        vals=[np.mean((v[:,:,j]-rr[:,:,j])[np.ix_(rows,m)]**2)**.5 for m in (a,z) for v in (bb,pp)]
                        w.writerow((k,s,name,ch,*np.round(vals,4)))
if __name__=="__main__":
    run(*sys.argv[1:])
