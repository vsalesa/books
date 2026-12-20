"""Measure D2's inner shoulder independently of its outer silhouette."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

WINDOWS = (("rise", 1277, 1285, 1), ("return", 1285, 1290, -1), ("outer", 1290, 1301, 1))

def run(original, retained, candidate, out):
    images = [registered(original)]
    images += [np.asarray(Image.open(p).convert("RGB"), float) for p in (retained, candidate)]
    assert all(im.shape == (259, 434, 3) for im in images)
    with open(out, "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("frame", "y", "sigma", "region", "x", "gradient", "correct_sign"))
        for name, image in zip(("ref", "992", "1037"), map(lum, images)):
            for y in range(266, 293):
                v = np.median(image[y-176:y-173,1273-876:1307-876], axis=0)
                for sigma in (.8, 1.4):
                    g = np.diff(gaussian_filter1d(v, sigma))
                    for region, lo, hi, sign in WINDOWS:
                        p = lo-1273+int(np.argmax(sign*g[lo-1273:hi-1273]))
                        writer.writerow((name, y, sigma, region, p+1273.5,
                                         round(g[p], 3), int(sign*g[p]>0)))

if __name__ == "__main__":
    run(*sys.argv[1:])
