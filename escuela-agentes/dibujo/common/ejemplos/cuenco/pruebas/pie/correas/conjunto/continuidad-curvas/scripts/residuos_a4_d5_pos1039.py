"""Measure A4 halo and D5 gray residual in the actual rendered 1039."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum,registered

def window(frame,x0,x1,y0,y1):
    return frame[y0-175:y1-175,x0-876:x1-876]

def read(p):
    return np.asarray(Image.open(p).convert("RGB"),float)

def run(original,retained,trial,out):
    r,b,t=registered(original),read(retained),read(trial)
    assert np.array_equal(window(b,1264,1273,255,287),window(t,1264,1273,255,287))
    assert np.array_equal(window(b,1104,1130,350,354),window(t,1104,1130,350,354))
    with open(out,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","metric","sigma","y","reference","retained","trial"))
        for s in (.55,1.15,1.85):
            for y in range(337,350):
                rows=[]
                for v in (r,b,t):
                    q=gaussian_filter(lum(v),s)
                    grad=np.diff(q[y-175])
                    old=np.maximum(grad[1110-876:1116-876],0).sum()
                    target=np.maximum(grad[1117-876:1122-876],0).sum()
                    # A light crest that falls again is different from the old rise.
                    reverse=np.maximum(-grad[1118-876:1127-876],0).sum()
                    rows.append((old,target,reverse))
                for k,vals in zip(("old_rise","target_rise","skin_reverse"),zip(*rows)):
                    w.writerow(("A4",k,s,y,*np.round(vals,4)))
            for y in range(264,275):
                rows=[]
                for v in (r,b,t):
                    block=gaussian_filter(v,(s,s,0))
                    near=window(block,1260,1264,y,y+1).mean(axis=(0,1))
                    left=window(block,1249,1255,y,y+1).mean(axis=(0,1))
                    d=near-left
                    rows.append((lum(d),d[0]-d[2],d[0]-d[1]))
                for k,vals in zip(("tone","R-B","R-G"),zip(*rows)):
                    w.writerow(("D5",k,s,y,*np.round(vals,4)))
if __name__=="__main__":
    run(*sys.argv[1:])
