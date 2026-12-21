"""Fit skin tone and protect the shadow slope independently; no image output."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import ease, lum, registered

Y,X=np.arange(262,277),np.arange(1245,1273)
PROBE=(Y>=269)&(Y<=271)
FIT=(.6,.85,1.4)
HOLD=(.65,1.15,1.65)
NY,NX=np.meshgrid(Y,X,indexing="ij")
ACTIVE=(NY>=265)&(NY<=273)&(NX>=1255)&(NX<=1263)
SHAPES=np.stack([ease(1-abs(NY-y)/3)*ease(1-abs(NX-x)/3)*ACTIVE
                 for y in range(265,274,2) for x in range(1255,1264,2)])

def features(v,s):
    z=gaussian_filter(v,s)
    g=np.diff(z,axis=1)
    tone=z[:,(X>=1260)&(X<=1263)].mean(axis=1)-z[:,(X>=1249)&(X<=1254)].mean(axis=1)
    # Detailed slopes on the skin and entry to the true shadow.
    skin=g[np.ix_(PROBE,(X[:-1]>=1259)&(X[:-1]<=1262))]
    shadow=g[np.ix_((Y>=266)&(Y<=274),(X[:-1]>=1263)&(X[:-1]<=1267))]
    return tone[PROBE],skin.ravel(),shadow.ravel()

def fit(ref,b,rgb):
    def design(v):
        return np.concatenate([np.r_[t*.85,f*1.6] for t,f,_ in (features(v,s) for s in FIT)])
    D=np.column_stack([design(v) for v in SHAPES]); z=design(b-ref)
    G=np.column_stack([np.concatenate([features(v,s)[2] for s in FIT]) for v in SHAPES])
    shadow_resid=np.concatenate([features(b-ref,s)[2] for s in FIT])
    # Never worsen the fit-scale shadow-entry slopes by more than rounding.
    bound=np.abs(shadow_resid)+.15
    raw=SHAPES[:,ACTIVE].T
    dy=np.diff(SHAPES,axis=1).reshape(len(SHAPES),-1).T
    dy=dy[np.any(dy,axis=1)]
    cap=float(np.quantile(np.abs(np.diff(gaussian_filter(ref,.85),axis=0)),.90))
    opt=minimize(lambda a:float(np.mean((D@a+z)**2)+.003*a@a),np.zeros(len(SHAPES)),
                 jac=lambda a:2*D.T@(D@a+z)/z.size+.006*a,method="SLSQP",
                 bounds=[(-45,45)]*len(SHAPES),constraints=[
                    LinearConstraint(G,-bound-shadow_resid,bound-shadow_resid),
                    LinearConstraint(raw,-rgb[ACTIVE].min(axis=1),255-rgb[ACTIVE].max(axis=1)),
                    LinearConstraint(dy,-cap,cap)],options={"maxiter":200,"ftol":1e-8})
    assert opt.success,opt.message
    d=np.tensordot(opt.x,SHAPES,axes=1)
    assert not d[~ACTIVE].any() and np.abs(np.diff(d,axis=0)).max()<=cap+1e-6
    return d

def run(original,retained,report):
    roi=np.ix_(Y-175,X-876)
    r=lum(registered(original))[roi]
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)[roi]
    b=lum(rgb); d=fit(r,b,rgb)
    u=rgb+d[:,:,None]
    assert u.min()>=-1e-6 and u.max()<=255+1e-6
    q=np.rint(u)
    assert np.array_equal(q[:,X>=1264],rgb[:,X>=1264])
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sigma","measure","at","before","after","ref"))
        for s in HOLD:
            tr,tb,tp=[features(v,s) for v in (r,b,lum(q))]
            for i,y in enumerate(Y[PROBE]):
                w.writerow((s,"tone",y,*np.round([tb[0][i],tp[0][i],tr[0][i]],4)))
            for i,name in ((1,"skin_slope"),(2,"shadow_slope")):
                w.writerow((s,name,"rmse",*[round(float(np.mean((u[i]-tr[i])**2)**.5),4) for u in (tb,tp)],0))

if __name__=="__main__":
    run(*sys.argv[1:])
