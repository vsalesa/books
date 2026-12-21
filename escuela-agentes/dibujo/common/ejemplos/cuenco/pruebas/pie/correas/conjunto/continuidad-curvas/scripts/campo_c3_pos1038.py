"""Partial C3 shoulder return; never emits an image."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from campo_relieve_acotado import solve_profile
from lote_planos_1015 import lum, registered

# Transpose the local window: normal is horizontal, along is vertical.
NORMAL=np.arange(1238,1258)
ALONG=np.arange(208,221)
COLS=(ALONG>=211)&(ALONG<=217)
RISE=(NORMAL[:-1]>=1244)&(NORMAL[:-1]<=1249)
FALL=(NORMAL[:-1]>=1250)&(NORMAL[:-1]<=1253)

def solve(r,b):
    return solve_profile(r,b,NORMAL,ALONG,COLS,FALL,RISE,1254,
                         (NORMAL>=1245)&(NORMAL<=1253),(ALONG[:-1]>=210)&(ALONG[:-1]<=217))

def run(original,retained,report):
    window=np.ix_(ALONG-175,NORMAL-876)
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)[window].transpose(1,0,2)
    r,b=lum(registered(original))[window].T,lum(rgb)
    control,_=solve(b,b)
    assert not control.any()
    field,cap=solve(r,b)
    modeled=rgb+field[:,:,None]
    assert 0<=modeled.min() and modeled.max()<=255
    assert np.array_equal(modeled[NORMAL>=1254],rgb[NORMAL>=1254])
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sigma","rows","fall_rmse_992","fall_rmse_model","protected_gradient_rmse_992",
                    "protected_gradient_rmse_model","reference_cap","field_max_step","field_peak"))
        for s in (.65,.8,1.4,1.65):
            rr,bb,pp=[np.diff(gaussian_filter(v,(s,s)),axis=0) for v in (r,b,b+field)]
            for name,xx in (("train",COLS&(ALONG%2==0)),("held",COLS&(ALONG%2==1)),("seams",~COLS)):
                def mse(v,mask):
                    return np.mean((v-rr)[np.ix_(mask,xx)]**2)**.5
                values=[mse(v,m) for m in (FALL,NORMAL[:-1]>=1254) for v in (bb,pp)]
                w.writerow((s,name,*np.round([*values,cap,np.max(abs(np.diff(field,axis=1))),np.max(abs(field))],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
