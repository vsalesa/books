"""Measure notch and skin lip relative to neighboring same-material samples."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum,registered

SCALES=(.55,1.05,1.85)
PLANS={
    # ROI, target and same-material anchors, x0/x1/y0/y1 (end-exclusive).
    "A1_skin":((1032,1045,297,312),(1036,1039,303,306),((1035,1039,307,310),(1040,1043,303,306))),
    "A4_skin":((1116,1132,339,353),(1122,1124,345,349),((1125,1128,345,349),)),
    "A4_leather":((1107,1122,339,353),(1114,1116,347,350),((1108,1111,346,349),(1112,1114,345,347))),
}
def sample(im,box):
    x,x1,y,y1=box
    return im[y-175:y1-175,x-876:x1-876]
def vectors(im,p):
    region,target,anchors=p
    local=sample(im,target).reshape(-1,3)
    side=np.concatenate([sample(im,b).reshape(-1,3) for b in anchors])
    delta=np.median(local,axis=0)-np.median(side,axis=0)
    return (lum(delta),delta[0]-delta[2],delta[0]-delta[1],
            np.ptp(np.quantile(lum(local),(.15,.85))))
def run(original,retained,old,trial,report):
    frames=[registered(original),*(np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,old,trial))]
    with open(report,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("profile","sigma","measure","reference","retained","1040","1041"))
        for s in SCALES:
            views=[gaussian_filter(im,(s,s,0)) for im in frames]
            for k,p in PLANS.items():
                m=[vectors(v,p) for v in views]
                for i,label in enumerate(("relative_luma","relative_R_minus_B","relative_R_minus_G","local_luma_p85_p15")):
                    w.writerow((k,s,label,*np.round([q[i] for q in m],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
