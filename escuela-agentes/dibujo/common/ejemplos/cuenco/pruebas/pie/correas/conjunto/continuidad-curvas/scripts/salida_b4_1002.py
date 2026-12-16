"""Measure the B4 contact transition, not the physical leather edge.

Run: python salida_b4_1002.py ORIGINAL.png SELECCION_999_ESTUDIO.png CARAS_1002_ESTUDIO.png OUTPUT.csv
Keep lote_perfiles_1001.py alongside this file. Requires Pillow, NumPy and SciPy.
"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref


def run(original, base, trial, out):
    with open(out, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("image", "x", "dx", "sigma", "rise_y", "rise",
                         "dip_y", "dip", "return_y", "return"))
        for name, image in (("original", read_ref(original)), ("999", Image.open(base)),
                            ("1002", Image.open(trial))):
            assert image.size == (434, 259)
            raster = np.asarray(image.convert("L"), dtype=float)
            for sigma in (0.7, 1, 1.3):
                g = np.gradient(gaussian_filter(raster, sigma), axis=0)
                for x in (1204, 1207, 1210, 1213):
                    for dx in (-1, 0, 1):
                        col = g[:, x + dx - 876]

                        def extremum(a, b, mode):
                            y = a + int(mode(col[a - 175:b + 1 - 175]))
                            return y, round(float(col[y - 175]), 2)

                        rise = extremum(339, 348, np.argmax)
                        dip = extremum(rise[0] + 1, 350, np.argmin)
                        recovery = extremum(dip[0] + 1, 355, np.argmax)
                        writer.writerow((name, x, dx, sigma, *rise, *dip, *recovery))


if __name__ == "__main__":
    run(*sys.argv[1:])
