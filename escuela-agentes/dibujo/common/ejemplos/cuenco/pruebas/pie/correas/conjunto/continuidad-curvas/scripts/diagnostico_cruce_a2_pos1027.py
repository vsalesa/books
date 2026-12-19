"""Measure the exposed far-side edge of strap B near A2, not strap width."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered


def scan(image, x):
    # Avoid individual pores: average three neighboring lines along the edge.
    col = gaussian_filter1d(image[:, x-877:x-874].mean(axis=1), .8)
    y0, y1 = 264, 298
    slopes = np.diff(col[y0-175:y1-174])
    indices = sorted(range(1, len(slopes)-1), key=lambda k: slopes[k])
    peaks = [k for k in indices if slopes[k] < 0 and
             slopes[k] <= min(slopes[k-1], slopes[k+1])]
    result = [(y0+k+.5, round(float(slopes[k]), 2)) for k in peaks[:2]]
    return (result + [("", "")]*2)[:2]


def main(original, retained, output):
    ref = lum(registered(original))
    old = lum(np.asarray(Image.open(retained).convert("RGB"), float))
    with open(output, "w", newline="") as out:
        w = csv.writer(out)
        w.writerow(["x", "image", "first_y", "first_slope", "second_y", "second_slope"])
        for x in range(1090, 1140):
            for name, image in (("original", ref), ("992", old)):
                p,q = scan(image,x)
                w.writerow([x,name,*p,*q])


if __name__ == "__main__":
    main(*sys.argv[1:])
