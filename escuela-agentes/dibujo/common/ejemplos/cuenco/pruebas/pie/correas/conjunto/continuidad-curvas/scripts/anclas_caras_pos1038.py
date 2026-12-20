"""Measure reference-relative RGB material anchors, without painting."""
import csv
import sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum, registered

REGIONS = {
    "A4": (range(338,350,2), ((1105,1109),(1113,1116),(1123,1127))),
    "C4": (range(188,202,2), ((1254,1257),(1263,1264),(1266,1267))),
}

def run(original, retained, candidate, out):
    frames = [registered(original)]
    frames += [np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,candidate)]
    assert all(im.shape==(259,434,3) for im in frames)
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("id","y","frame","signal","left","inside","right","inside_minus_left","inside_minus_right","right_minus_left"))
        for k,(rows,boxes) in REGIONS.items():
            for y in rows:
                for name,rgb in zip(("ref","992","1038"),frames):
                    channels=np.stack((lum(rgb),rgb[:,:,0]-rgb[:,:,2],rgb[:,:,0]-rgb[:,:,1]),axis=2)
                    values=[np.median(channels[y-177:y-172,lo-876:hi+1-876],axis=(0,1)) for lo,hi in boxes]
                    for sig,(l,m,r) in zip(("Y","R-B","R-G"),zip(*values)):
                        writer.writerow((k,y,name,sig,*[round(v,3) for v in (l,m,r,m-l,m-r,r-l)]))

if __name__=="__main__":
    run(*sys.argv[1:])
