"""Audit signed transition mass and actual longitudinal seams after trial 1040."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum,registered

# Orient every region normal-by-along. Ranges refer to the full page.
# Candidate paths and old paths are evaluated on a common signed gradient field.
REGIONS={
    "A1":("x",(1008,1045),(289,313),(1016,1039),(296.5,300.5),(301.5,305.5),1),
    "A4":("y",(333,356),(1103,1131),(338,351),(1117.5,1121.5),(1111.5,1116.5),1),
    "C4":("y",(190,210),(1253,1269),(196,206),(1262.5,1264.5),(1258.5,1261.5),-1),
    "D3":("y",(281,299),(1266,1287),(286,296),(1275.5,1278.5),(1271.5,1274.5),-1),
}
SCALES=(.55,1.05,1.85)
def read(original,retained,trial):
    frames=[registered(original),*(np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,trial))]
    assert all(v.shape==(259,434,3) for v in frames)
    return list(map(lum,frames))

def audit(frames):
    for k,(axis,a_r,n_r,core,win,old,sign) in REGIONS.items():
        a,n=np.arange(*a_r),np.arange(*n_r)
        a0,n0=a[:-1]+.5,n[:-1]+.5
        roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
        normal=(n0>=min(win[0],old[0]))&(n0<=max(win[1],old[1]))
        inside=(n0>=win[0])&(n0<=win[1])
        prior=(n0>=old[0])&(n0<=old[1])
        for s in SCALES:
            q=[gaussian_filter(v,s)[roi] for v in frames]
            if axis=="y":
                q=[v.T for v in q]
            ds=[np.diff(v,axis=1) for v in q]
            dz=[sign*np.diff(v,axis=0) for v in q]
            for i,z in enumerate(a):
                if not core[0]<=z<core[1]:
                    continue
                peaks=[n0[normal][np.argmax(v[normal,i])] for v in dz]
                oldmass=[np.maximum(v[prior,i],0).sum() for v in dz]
                mass=[np.maximum(v[inside,i],0).sum() for v in dz]
                yield k,s,z,"normal_peak",*peaks,None
                yield k,s,z,"old_signed_mass",*oldmass,None
                yield k,s,z,"target_signed_mass",*mass,None
            for i,z in enumerate(a0):
                if not core[0]<=z<core[1]:
                    continue
                # Locate by the new residual, then compare exactly that coordinate.
                errors=np.abs(ds[2][:,i]-ds[0][:,i])
                j=int(np.argmax(errors))
                yield k,s,z,"long_residual_max",*[v[j,i] for v in ds],n[j]
                rms=[np.mean((v[:,i]-ds[0][:,i])**2)**.5 for v in ds]
                yield k,s,z,"long_rmse",*rms,None

def run(original,retained,trial,report):
    frames=read(original,retained,trial)
    with open(report,"w",newline="") as out:
        w=csv.writer(out,lineterminator="\n")
        w.writerow(("id","sigma","station","metric","ref","base992","trial1040","normal_coord"))
        for k,s,z,name,*vals in audit(frames):
            w.writerow((k,s,z,name,*(round(float(v),4) if v is not None else "" for v in vals)))

if __name__=="__main__":
    run(*sys.argv[1:])
