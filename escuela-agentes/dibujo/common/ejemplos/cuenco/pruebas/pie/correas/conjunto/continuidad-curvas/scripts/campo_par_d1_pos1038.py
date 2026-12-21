"""Fit the adjacent D1 slopes together, with an explicit old-edge cap."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from campo_d1_pos1038 import NORMAL, ALONG, ACTIVE, VALLEY, OLD, RETURN
from lote_planos_1015 import ease, lum, registered

SCALES=(.65,.8,1.4,1.65)
TRAIN=ACTIVE&(ALONG%2==0)
HOLD=ACTIVE&~TRAIN
JOIN=~ACTIVE
SUPPORT=(NORMAL>1265)&(NORMAL<1278)
EDGE=VALLEY|RETURN|OLD

def grad(v,s):
    return np.diff(gaussian_filter(v,s),axis=0)

def solve(r,b):
    if np.array_equal(r,b):
        return np.zeros_like(b)
    xn,yn=np.meshgrid(NORMAL,ALONG,indexing="ij")
    shapes=np.stack([ease(1-abs(xn-x)/3)*ease(1-abs(yn-y)/2.8)*SUPPORT[:,None]*ACTIVE
                     for x in (1267,1269,1271,1273,1275,1277) for y in (244,246,248)])
    def features(v):
        return np.concatenate([grad(v,s)[np.ix_(EDGE,TRAIN)].ravel() for s in (.8,1.4)])
    W=np.column_stack([features(v) for v in shapes])
    offset=features(b-r)
    def loss(a):
        e=W@a+offset
        return float(e@e/e.size+.001*(a@a))
    def jac(a):
        return 2*W.T@(W@a+offset)/offset.size+.002*a
    def guard(v,s):
        return grad(v,s)[np.ix_(OLD,ACTIVE)]
    # Allow position changes but never strengthen the old maximum in any
    # supported row. A zero edit always satisfies the upper bound.
    G=np.column_stack([np.concatenate([guard(v,s).ravel() for s in SCALES]) for v in shapes])
    bound=np.concatenate([(np.max(guard(b,s),axis=0,keepdims=True)-guard(b,s)).ravel() for s in SCALES])
    longitudinal=np.stack([np.diff(v,axis=1).ravel() for v in shapes],axis=1)
    cap=float(np.quantile(np.abs(np.diff(gaussian_filter(r,.8),axis=1)),.9))
    opt=minimize(loss,np.zeros(len(shapes)),jac=jac,method="SLSQP",
                 bounds=[(-35,35)]*len(shapes),
                 constraints=[LinearConstraint(G,-np.inf,bound),
                              LinearConstraint(longitudinal,-cap,cap)],
                 options={"maxiter":250,"ftol":1e-8})
    if not opt.success or np.max(G@opt.x-bound)>1e-6 or np.max(abs(longitudinal@opt.x))>cap+1e-6:
        raise RuntimeError(opt.message)
    return np.tensordot(opt.x,shapes,axes=1)

def run(original,retained,report):
    window=np.ix_(ALONG-175,NORMAL-876)
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)[window].transpose(1,0,2)
    r,b=lum(registered(original))[window].T,lum(rgb)
    field=solve(r,b)
    assert not field[~SUPPORT].any() and not field[:,~ACTIVE].any()
    assert not solve(b,b).any()
    assert 0<=(rgb+field[:,:,None]).min() and (rgb+field[:,:,None]).max()<=255
    # Independent evaluation uses quantized pixels even though no image is emitted.
    candidate=lum(np.rint(rgb+field[:,:,None]))
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sigma","rows","valley_base","valley_model","return_base","return_model",
                    "old_peak_base","old_peak_model","old_peak_worst_row_gain"))
        for s in SCALES:
            rr,bb,pp=[grad(v,s) for v in (r,b,candidate)]
            for name,xx in (("train",TRAIN),("held",HOLD),("seams",JOIN)):
                def rms(v,mask):
                    return np.mean((v-rr)[np.ix_(mask,xx)]**2)**.5
                values=[rms(v,m) for m in (VALLEY,RETURN) for v in (bb,pp)]
                old=[v[np.ix_(OLD,xx)].max(axis=0) for v in (bb,pp)]
                w.writerow((s,name,*np.round([*values,*[a.max() for a in old],max(old[1]-old[0])],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
