"""Recover the inner D1 valley, with the old outer rising flank held fixed."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from campo_relieve_acotado import solve_profile
from lote_planos_1015 import lum, registered

NORMAL=np.arange(1264,1282)
ALONG=np.arange(240,253)
ACTIVE=(ALONG>=243)&(ALONG<=249)
VALLEY=(NORMAL[:-1]>=1267)&(NORMAL[:-1]<=1270)
RETURN=(NORMAL[:-1]>=1272)&(NORMAL[:-1]<=1273)
OLD=(NORMAL[:-1]>=1274)&(NORMAL[:-1]<=1276)

def solve(r,b):
    # Sign inversion uses the same compact two-flank solver for a dark valley.
    correction,cap=solve_profile(-r,-b,NORMAL,ALONG,ACTIVE,RETURN,VALLEY,1274,
                         (NORMAL>=1267)&(NORMAL<=1273),(ALONG[:-1]>=242)&(ALONG[:-1]<=249))
    return -correction,cap

def run(original,retained,report):
    window=np.ix_(ALONG-175,NORMAL-876)
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)[window].transpose(1,0,2)
    r,b=lum(registered(original))[window].T,lum(rgb)
    control,_=solve(b,b)
    assert not control.any()
    field,cap=solve(r,b)
    modeled=rgb+field[:,:,None]
    assert 0<=modeled.min() and modeled.max()<=255
    assert np.array_equal(modeled[NORMAL>=1274],rgb[NORMAL>=1274])
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sigma","rows","valley_rmse_992","valley_rmse_model","return_rmse_992",
                    "return_rmse_model","old_peak_992","old_peak_model","reference_cap","field_max_step"))
        for s in (.65,.8,1.4,1.65):
            rr,bb,pp=[np.diff(gaussian_filter(v,(s,s)),axis=0) for v in (r,b,b+field)]
            for name,xx in (("train",ACTIVE&(ALONG%2==0)),("held",ACTIVE&(ALONG%2==1)),("seams",~ACTIVE)):
                def rms(v,mask):
                    return np.mean((v-rr)[np.ix_(mask,xx)]**2)**.5
                values=[rms(v,m) for m in (VALLEY,RETURN) for v in (bb,pp)]
                peak=[v[np.ix_(OLD,xx)].max() for v in (bb,pp)]
                w.writerow((s,name,*np.round([*values,*peak,cap,np.max(abs(np.diff(field,axis=1)))],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
