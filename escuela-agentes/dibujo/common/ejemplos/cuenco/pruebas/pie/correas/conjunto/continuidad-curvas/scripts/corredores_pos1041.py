"""Measure eight separate pending sites without counting protected controls."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum,registered

SCALES=(.65,1.15,1.65)
# axis, measured along stations, normal target, independent neighbor, polarity.
PLANS={
    "A3":("y",range(351,355),(1086.5,1089.5),(1094.5,1098.5),-1),
    "A4L":("y",range(347,350),(1116.5,1118.5),(1121.5,1123.5),1),
    "A5":("x",range(1143,1147),(367.5,370.5),(372.5,374.5),1),
    "B4":("x",range(1217,1221),(345.5,347.5),(353.5,356.5),1),
    "C1":("x",range(1191,1196),(223.5,225.5),(227.5,229.5),-1),
    "D1":("y",range(251,255),(1270.5,1272.5),(1278.5,1282.5),-1),
    "D2":("y",range(285,288),(1282.5,1283.5),(1287.5,1290.5),1),
    "D4":("x",range(1250,1255),(330.5,332.5),(341.5,345.5),1),
}
# Patch placements keep C1 distinct from its previous x<=1190 field,
# protect A5 lower support y>=373, D4 distal contact y>=339 for this pass.
SUPPORT={
    "A3":((351,356),(1083,1093)),
    "A4L":((345,350),(1113,1121)),
    "A5":((1143,1148),(365,371)),
    "B4":((1217,1222),(343,351)),
    "C1":((1191,1197),(221,228)),
    "D1":((251,255),(1267,1276)),
    "D2":((285,288),(1282,1287)),
    "D4":((1250,1256),(327,339)),
}

def run(original,retained,trial,out):
    r,b,t=map(lum,[registered(original),*(np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,trial))])
    with open(out,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("id","sigma","station","band","reference_mean","base_mean","trial_mean",
                    "reference_peak","base_at_reference","trial_at_reference"))
        for s in SCALES:
            images=[gaussian_filter(im,s) for im in (r,b,t)]
            for k,(axis,a,target,control,sign) in PLANS.items():
                lo=int(min(target[0],control[0]))
                hi=int(max(target[1],control[1]))+2
                n=np.arange(lo,hi); mid=n[:-1]+.5
                for a0 in a:
                    profiles=[sign*np.diff(im[n-175,a0-876] if axis=="x" else im[a0-175,n-876])
                              for im in images]
                    for label,(u,v) in (("target",target),("neighbor",control)):
                        m=(mid>=u)&(mid<=v)
                        ri=np.flatnonzero(m)[np.argmax(profiles[0][m])]
                        vals=[g[m].mean() for g in profiles]+[profiles[0][ri],profiles[1][ri],profiles[2][ri]]
                        w.writerow((k,s,a0,label,*np.round(vals,4)))
if __name__=="__main__":
    run(*sys.argv[1:])
