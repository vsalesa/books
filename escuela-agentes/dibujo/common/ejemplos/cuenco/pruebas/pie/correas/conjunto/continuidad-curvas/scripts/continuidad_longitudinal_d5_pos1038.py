"""Measure longitudinal D5 gradients; separate skin from the protected shadow."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

WINDOWS={"inner":(1255,1259),"approach":(1260,1263),"shadow_hold":(1264,1272)}
def run(original,retained,candidate,out):
    r=registered(original)
    b,a=[np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,candidate)]
    assert r.shape==b.shape==a.shape==(259,434,3)
    held=np.s_[255-175:287-175,1264-876:1273-876]
    assert np.array_equal(b[held],a[held])
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("frame","strip","sigma","y_mid","tone_median","delta_next_y","normalized_delta_next_y"))
        for name,img in zip(("ref","992","1038"),map(lum,(r,b,a))):
            buf=img[257-175:280-175]
            anchor=np.median(buf[:,1249-876:1255-876],axis=1)
            for k,(lo,hi) in WINDOWS.items():
                current=np.median(buf[:,lo-876:hi+1-876],axis=1)
                for s in (.8,1.4):
                    v=gaussian_filter1d(current,s)
                    vn=gaussian_filter1d(current-anchor,s)
                    for i,(d,dn) in enumerate(zip(np.diff(v),np.diff(vn))):
                        writer.writerow((name,k,s,257.5+i,round(v[i],3),round(d,3),round(dn,3)))

if __name__=="__main__":
    run(*sys.argv[1:])
