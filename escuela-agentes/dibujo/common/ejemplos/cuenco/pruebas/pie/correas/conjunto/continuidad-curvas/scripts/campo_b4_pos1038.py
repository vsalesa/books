"""Prepare and audit a conservative B4 correction field; no image output."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from campo_relieve_acotado import solve_profile
from lote_planos_1015 import lum, registered

XS=np.arange(1205,1218)
YS=np.arange(339,361)
COLS=(XS>=1207)&(XS<=1215)
FALL=(YS[:-1]>=351)&(YS[:-1]<=355)
RISE=(YS[:-1]>=343)&(YS[:-1]<351)

def solve(r,b):
    return solve_profile(r,b,YS,XS,COLS,FALL,RISE,356,
                         (YS>=344)&(YS<=355),(XS[:-1]>=1206)&(XS[:-1]<=1215))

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
