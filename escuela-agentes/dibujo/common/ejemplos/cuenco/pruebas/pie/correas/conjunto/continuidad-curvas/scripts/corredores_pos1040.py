"""Measure six follow-up profiles beyond the supports rendered in trial 1040."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum,registered

SCALES=(.65,1.15,1.65)
# Each target is a fixed interval; don't replace it with a peak elsewhere.
# Inspect neighboring surface or support separately.
PLANS={
    "A2":("x",range(1114,1118),(305.5,307.5),(309.5,312.5),-1),
    "B1":("x",range(1159,1163),(322.5,324.5),(317.5,319.5),-1),
    "B2":("x",range(1180,1185),(305.5,307.5),(294.5,298.5),-1),
    "C3":("y",range(218,221),(1249.5,1250.5),(1251.5,1253.5),1),
    "D2":("y",range(281,285),(1278.5,1282.5),(1287.5,1290.5),1),
    "D5":("y",range(273,276),(1256.5,1258.5),(1263.5,1266.5),1),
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
