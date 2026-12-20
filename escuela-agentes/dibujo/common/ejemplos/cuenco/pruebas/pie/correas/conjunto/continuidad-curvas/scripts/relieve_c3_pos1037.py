"""Measure C3's return of light and its separate drop on registered crops."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

def run(original, retained, volume, candidate, output):
    images = [registered(original)]
    images += [np.asarray(Image.open(p).convert("RGB"), float) for p in (retained, volume, candidate)]
    assert all(im.shape == (259, 434, 3) for im in images)
    with open(output, "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("frame", "y", "sigma", "rise_x", "rise", "fall_x", "fall", "signed_pair"))
        for name, image in zip(("ref", "992", "1036", "1037"), map(lum, images)):
            for y in range(209, 218):
                v = np.median(image[y-176:y-173, 1236-876:1265-876], axis=0)
                for sigma in (.8, 1.4):
                    g = np.diff(gaussian_filter1d(v, sigma))
                    r = 8 + int(np.argmax(g[8:13]))
                    d = max(r + 2, 13)
                    d += int(np.argmin(g[d:18]))
                    writer.writerow((name, y, sigma, 1236.5+r, round(g[r], 3),
                                     1236.5+d, round(g[d], 3), int(g[r]>0 and g[d]<0)))

if __name__ == "__main__":
    run(*sys.argv[1:])
