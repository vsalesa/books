"""Measure registered luminance valleys and ridges at A5 and D4, without painting."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

def luminance(path):
    return np.asarray(Image.open(path).convert("RGB"), float) @ [.2126, .7152, .0722]

def measure(ref, study):
    y, x = np.indices((259, 434), dtype=float)
    registered = map_coordinates(luminance(ref),
        (237.47354+1.32193154*y+.03077790*x, 1222.65518+1.3210791*x-.03008875*y),
        order=1)
    candidate = luminance(study)
    assert candidate.shape == registered.shape
    yield ("image","zone","x","valley_y","ridge_y","valley_Yp","ridge_Yp","rise_Yp","upper_drop_Yp")
    for label, img in (("reference", registered), ("1008", candidate)):
        v = gaussian_filter(img, .8)
        windows = [("A5", x0, 391, 397, 398, 402) for x0 in range(1062,1077,2)]
        windows += [("D4", x0, lo,hi,p,q) for x0,lo,hi,p,q in
                    [(1245,327,332,334,343),(1249,326,331,332,342),
                     (1253,326,331,332,340),(1257,325,331,332,338),
                     (1261,324,329,330,337),(1265,323,328,329,336)]]
        for zone, x0, lo, hi, p, q in windows:
            s = v[:,x0-876]
            i = min(range(lo,hi+1), key=lambda k:s[k-175])
            j = max(range(p,q+1), key=lambda k:s[k-175])
            low, high = s[i-175], s[j-175]
            drop = np.median(s[lo-6-175:lo-3-175])-low
            yield label,zone,x0,i,j,*(round(float(z),1) for z in [low,high,high-low,drop])

if __name__ == "__main__":
    csv.writer(sys.stdout, lineterminator="\n").writerows(measure(*sys.argv[1:]))
