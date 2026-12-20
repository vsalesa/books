"""Audit whether the 1036 volume changes introduce unsupported slope reversals."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered
from diagnostico_secciones_pos1035 import SECTIONS

def measure(original, base, candidate, output):
    images = [lum(registered(original))]
    images += [lum(np.asarray(Image.open(p).convert("RGB"), float))
               for p in (base, candidate)]
    offsets = np.arange(-12, 13)
    with open(output, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["zone", "axis", "station", "center", "sigma", "offset_from",
                         "reference_slope", "retained_slope", "candidate_slope",
                         "new_opposite_ge3"])
        for zone in ("A1", "B2", "C2", "D5"):
            axis, stations = SECTIONS[zone]
            for p,q in stations:
                for sigma in (0.8, 1.4):
                    slopes = []
                    for a in images:
                        v = (np.median(a[q+offsets-175,p-877:p-874],axis=1) if axis == "x"
                             else np.median(a[p-176:p-173,q+offsets-876],axis=0))
                        slopes.append(np.diff(gaussian_filter1d(v,sigma)))
                    for d,r,b,c in zip(offsets,*slopes):
                        opposite = abs(r)>=3 and abs(c)>=3 and r*c<0
                        new = opposite and not (abs(b)>=3 and r*b<0)
                        writer.writerow([zone,axis,p,q,sigma,d,*[f"{v:.4f}" for v in (r,b,c)],int(new)])

if __name__ == "__main__":
    measure(*sys.argv[1:])
