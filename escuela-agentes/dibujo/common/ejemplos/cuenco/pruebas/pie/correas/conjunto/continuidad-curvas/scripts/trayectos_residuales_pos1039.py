"""Audit signed transition mass and location at A1, C4 and D3 after rendering."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.stats import wasserstein_distance
from lote_planos_1015 import lum,registered

PLANS={
    # along orientation, stations, full normal window, focus window, old region, sign
    "A1":("x",range(1018,1029),(292,309),(295,305),(301.5,304.5),1),
    "C4":("y",range(185,200),(1253,1270),(1257,1267),(1258.5,1261.5),-1),
    "D3":("y",range(287,294),(1269,1285),(1271,1281),(1271.5,1274.5),-1),
}

def profile(frame,along,normal,axis):
    if axis=="x":
        return np.median(frame[np.ix_(normal-175,np.arange(along-1,along+2)-876)],axis=1)
    return np.median(frame[np.ix_(np.arange(along-1,along+2)-175,normal-876)],axis=0)

def run(original,retained,trial,out):
    r,b,t=map(lum,[registered(original),*(np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,trial))])
    with open(out,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","station","sigma","frame","ref_peak","peak","mass","old_mass_fraction",
                    "within_one_px_target_fraction","ref_shape_distance_px"))
        for k,(axis,steps,bounds,focus,old,sign) in PLANS.items():
            n=np.arange(*bounds); mid=n[:-1]+.5
            m=(mid>=focus[0])&(mid<=focus[1])
            pos=mid[m]
            previous=(pos>=old[0])&(pos<=old[1])
            for a in steps:
                for s in (.55,1.15,1.85):
                    profiles=[profile(im,a,n,axis) for im in (r,b,t)]
                    weights=[np.maximum(0,sign*np.diff(gaussian_filter1d(v,s))[m]) for v in profiles]
                    refpos=pos[np.argmax(weights[0])]
                    target=np.abs(pos-refpos)<=1
                    for frame,v in zip(("ref","992","1039"),weights):
                        mass=float(v.sum())
                        if mass<=1e-8 or not weights[0].sum()>0:
                            w.writerow((k,a,s,frame,refpos,"",0,"","",""))
                            continue
                        distance=wasserstein_distance(pos,pos,weights[0],v)
                        w.writerow((k,a,s,frame,refpos,pos[np.argmax(v)],*np.round([
                            mass,v[previous].sum()/mass,v[target].sum()/mass,distance],4)))
if __name__=="__main__":
    run(*sys.argv[1:])
