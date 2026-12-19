"""Measure the bright lip of A, separately from the exposed top boundary of B."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

# Patch coordinates of the visible diagonal from the aligned reference crop.
STATIONS = [(280,1092), (283,1093), (286,1092), (289,1097),
            (292,1098), (295,1100), (298,1102), (301,1103), (304,1104)]


def main(original, retained, output):
    ref = lum(registered(original))
    base = lum(np.asarray(Image.open(retained).convert("RGB"), float))
    with open(output, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["y","anchor_x","image","smoothing_sigma","rise_x","rise","fall_x","fall"])
        for y,x in STATIONS:
            for sigma in (.75, .9, 1.25):
                for name, image in (("original", ref), ("992", base)):
                    slope = np.diff(gaussian_filter1d(image[y-176:y-173,:].mean(axis=0),sigma))
                    rise = max(range(x-1,x+2), key=lambda k:slope[k-876])
                    fall = min(range(x+1,x+5), key=lambda k:slope[k-876])
                    writer.writerow([y,x,name,sigma,rise,round(float(slope[rise-876]),2),
                                     fall,round(float(slope[fall-876]),2)])


if __name__ == "__main__":
    main(*sys.argv[1:])
