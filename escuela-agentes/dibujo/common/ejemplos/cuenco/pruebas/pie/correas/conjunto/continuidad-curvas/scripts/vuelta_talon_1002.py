"""Diagnostic-only. Run: python vuelta_talon_1002.py ORIGINAL.png SELECCION_999_ESTUDIO.png CARAS_1002_ESTUDIO.png OUT.csv
Requires Pillow, NumPy, SciPy and lote_perfiles_1001.py alongside this file.
"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

STATIONS = {"C4": (202, 205, 209, 213, 216, 218),
            "D1": (244, 246, 250, 254, 257, 260),
            "D3": (295, 298, 301, 304, 307, 310, 313)}


def run(original, base, trial, out):
    with open(out, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("image", "id", "y", "dy", "sigma", "x", "gradient",
                         "next_x", "next_gradient", "outer_x"))
        for label, im in (("original", read_ref(original)), ("999", Image.open(base)),
                          ("1002", Image.open(trial))):
            assert im.size == (434,259)
            arr = np.asarray(im.convert("L"), dtype=float)
            for sigma in (0.7, 1.0, 1.4):
                p = gaussian_filter(arr, sigma)
                grad = np.gradient(p, axis=1)
                for ident, heights in STATIONS.items():
                    for y in heights:
                        for dy in (-1, 0, 1):
                            row = grad[y + dy - 175]

                            def ext(a, b, mode):
                                x = a + int(mode(row[a - 876:b + 1 - 876]))
                                return x, round(float(row[x - 876]), 2)

                            if ident == "C4":
                                a = ext(1264, 1285, np.argmax)
                                b, c = ("", ""), ""
                            elif ident == "D1":
                                a = ext(1275, 1291, np.argmax)
                                b, c = ("", ""), ""
                            else:
                                a = ext(1269, 1278, np.argmin)
                                b = ext(a[0] + 2, min(a[0] + 7, 1285), np.argmax)
                                c = ext(1287, 1299, np.argmax)[0]
                            writer.writerow((label, ident, y, dy, sigma, *a, *b, c))


if __name__ == "__main__":
    run(*sys.argv[1:])
