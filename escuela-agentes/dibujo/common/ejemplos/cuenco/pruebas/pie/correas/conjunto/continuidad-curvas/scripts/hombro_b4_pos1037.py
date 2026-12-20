"""Read-only comparison of B4's rise and fall, separate from sole contact."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum, registered

def run(original, retained, candidate, output):
    a = [registered(original)]
    a += [np.asarray(Image.open(p).convert("RGB"), dtype=float) for p in (retained, candidate)]
    assert all(v.shape == (259, 434, 3) for v in a)
    with open(output, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(("frame", "x", "sigma", "rise_y", "rise", "fall_y", "fall",
                    "peak_spacing_not_width", "deep_drop_y", "deep_drop"))
        for name, image in zip(("ref", "992", "1037"), map(lum, a)):
            for x in range(1201, 1222):
                profile = np.median(image[335-175:364-175, x-877:x-874], axis=1)
                for sigma in (.8, 1.4):
                    g = np.diff(gaussian_filter1d(profile, sigma))
                    r = 5 + np.argmax(g[5:16])
                    d = r + 2 + np.argmin(g[r+2:22])
                    s = 22 + np.argmin(g[22:27])
                    w.writerow((name, x, sigma, r+335.5, round(g[r], 3),
                                d+335.5, round(g[d], 3), d-r, s+335.5, round(g[s], 3)))

if __name__ == "__main__":
    run(*sys.argv[1:])
