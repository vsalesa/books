"""A2 diagnostic. Run: python arco_a2_1002.py ORIGINAL.png SELECCION_999_ESTUDIO.png CARAS_1002_ESTUDIO.png OUT.csv
Requires Pillow, NumPy, SciPy and lote_perfiles_1001.py alongside this file.
"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

STATIONS = ((1058, 246), (1063, 250), (1068, 255), (1073, 260),
            (1078, 267), (1083, 274), (1088, 278), (1093, 283))


def run(original, base, trial, out):
    with open(out, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("image", "x", "nominal_y", "dx", "sigma",
                         "upper_min_y", "upper_gradient", "lower_min_y", "lower_gradient"))
        for label, im in (("original", read_ref(original)), ("999", Image.open(base)),
                          ("1002", Image.open(trial))):
            assert im.size == (434, 259)
            arr = np.asarray(im.convert("L"), dtype=float)
            for sigma in (0.7, 1.0, 1.4):
                grad = np.gradient(gaussian_filter(arr, sigma), axis=0)
                for x, y in STATIONS:
                    for dx in (-1, 0, 1):
                        col = grad[:, x + dx - 876]

                        def minimum(a, b):
                            iy = a + int(np.argmin(col[a - 175:b + 1 - 175]))
                            return iy, round(float(col[iy - 175]), 2)

                        writer.writerow((label, x, y, dx, sigma, *minimum(y - 7, y + 6),
                                         *minimum(y + 7, y + 21)))


if __name__ == "__main__":
    run(*sys.argv[1:])
