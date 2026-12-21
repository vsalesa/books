"""Measure reachable signed peak transfer before rendering 1040."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import linprog
from lote_planos_1015 import ease, lum, registered
from campos_remates_pos1039 import PLANS

# Avoid fitting at the collars, where original registration is less certain.
STATIONS={"A1":(1018,1020,1022),"A4":(342,344,346),
          "C4":(198,199),"D3":(288,290,292)}
FIT=(.8,1.4)
READ=(.65,1.15,1.65)

def grad(v,s):
    return np.diff(gaussian_filter(v,s),axis=0)

def fit(ref,base,n,a,inside_n,inside_a,target,sign,key,rgb):
    nn,aa=np.meshgrid(n,a,indexing="ij")
    active=(nn>=inside_n[0])&(nn<inside_n[1])&(aa>=inside_a[0])&(aa<inside_a[1])
    S=np.stack([ease(1-abs(nn-i)/2.8)*ease(1-abs(aa-j)/3.2)*active
                for i in range(*inside_n) for j in range(*inside_a,2)])
    length=len(S)
    clauses=[]; caps=[]; slack=[]
    def add(rows,bounds,relax=False):
        rows=np.atleast_2d(rows)
        clauses.extend(rows); caps.extend(np.broadcast_to(bounds,(len(rows),)))
        slack.extend([float(relax)]*len(rows))
    dx=np.diff(S,axis=2).reshape(length,-1).T
    dx=dx[np.any(dx,axis=1)]
    cap=float(np.quantile(np.abs(np.diff(gaussian_filter(ref,.8),axis=1)),.9))
    add(dx,cap); add(-dx,cap)
    # Bound transverse wiggles from localized bases, without enforcing the old contour.
    d2=np.diff(S,n=2,axis=1).reshape(length,-1).T
    d2=d2[np.any(d2,axis=1)]
    normal_cap=max(3.,float(np.quantile(np.abs(np.diff(gaussian_filter(ref,.8),n=2,axis=0)),.95)))
    add(d2,normal_cap); add(-d2,normal_cap)
    px=S[:,active].T
    add(px,255-rgb[active].max(axis=1))
    add(-px,rgb[active].min(axis=1))
    for s in FIT:
        rr,bb=[sign*grad(v,s) for v in (ref,base)]
        SS=np.stack([sign*grad(v,s) for v in S],axis=-1)
        w=np.flatnonzero(target)
        for col in np.flatnonzero(np.isin(a,STATIONS[key])):
            peak=w[np.argmax(rr[w,col])]
            competitor=w[np.abs(w-peak)>1]
            add(SS[competitor,col]-SS[peak,col],bb[peak,col]-bb[competitor,col]-.75,True)
            # Do not satisfy the relative test by flattening the whole profile.
            add(-SS[peak,col],bb[peak,col]-.65*rr[peak,col],True)
    P=np.asarray(clauses); c=np.asarray(caps); sl=np.asarray(slack)
    g=np.column_stack([P,-sl])
    box=[(-38,38)]*length+[(0,None)]
    first=linprog(np.r_[np.zeros(length),1.],A_ub=g,b_ub=c,bounds=box,method="highs")
    assert first.success,(key,first.message)
    # Pick a low-energy representative within 0.1 luminance units of the optimum.
    from scipy.optimize import minimize, LinearConstraint
    e0=first.x[:-1]
    relaxed=c+sl*(first.x[-1]+.1)
    fit=minimize(lambda v: float(v@v),e0,jac=lambda v:2*v,method="SLSQP",
                 bounds=box[:-1], constraints=[LinearConstraint(P,-np.inf,relaxed)],
                 options={"maxiter":200,"ftol":1e-7})
    coeff=fit.x if fit.success else e0
    assert np.max(P@coeff-relaxed)<1e-5
    delta=np.tensordot(coeff,S,axes=1)
    assert not delta[~active].any()
    return delta,first.x[-1],cap,normal_cap

def run(original,retained,report):
    ref=lum(registered(original))
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","sigma","scope","station","ref_peak","before_peak","after_peak",
                    "slack_min","longitudinal_cap","curvature_cap","local_rmse_before","local_rmse_after"))
        for k in STATIONS:
            axis,ar,nr,ea,en,windows,sign=PLANS[k]
            a,n=np.arange(*ar),np.arange(*nr)
            roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
            r,b=ref[roi],rgb[roi]
            if axis=="y":
                r,b=r.T,b.transpose(1,0,2)
            center=n[:-1]+.5
            m=np.logical_or.reduce([(center>=i)&(center<=j) for i,j in windows])
            d,smin,cap,ccap=fit(r,lum(b),n,a,en,ea,m,sign,k,b)
            u=b+d[:,:,None]
            assert u.min()>=-1e-6 and u.max()<=255+1e-6,k
            for s in READ:
                rr,bb,pp=[grad(z,s) for z in (r,lum(b),lum(np.rint(u)))]
                for col in np.flatnonzero((a>=ea[0]-1)&(a<=ea[1])):
                    station=a[col]
                    scope="fit_station" if station in STATIONS[k] else "held_station" if ea[0]<=station<ea[1] else "join"
                    peaks=[center[m][np.argmax(sign*g[m,col])] for g in (rr,bb,pp)]
                    rms=[np.mean((g[m,col]-rr[m,col])**2)**.5 for g in (bb,pp)]
                    w.writerow((k,s,scope,station,*peaks,*np.round([smin,cap,ccap,*rms],4)))

if __name__=="__main__":
    run(*sys.argv[1:])
