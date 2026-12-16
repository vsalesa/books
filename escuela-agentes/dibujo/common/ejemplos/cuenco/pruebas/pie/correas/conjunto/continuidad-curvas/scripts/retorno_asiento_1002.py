"""Diagnostic-only. Run: python retorno_asiento_1002.py ORIGINAL.png SELECCION_999_ESTUDIO.png CARAS_1002_ESTUDIO.png OUT.csv
Requires Pillow, NumPy, SciPy and lote_perfiles_1001.py alongside this file.
"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

A3 = ((330, 1058), (334, 1060), (338, 1062), (342, 1064), (346, 1065), (350, 1066))
D4 = ((1254, 331), (1259, 330), (1264, 329), (1269, 329))


def run(original, base, trial, out):
    with open(out, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("image", "id", "station", "nominal", "shift", "sigma",
                         "turn", "turn_value", "flank1", "flank1_value",
                         "flank2", "flank2_value"))
        for label, im in (("original", read_ref(original)), ("999", Image.open(base)),
                          ("1002", Image.open(trial))):
            assert im.size == (434,259)
            arr = np.asarray(im.convert("L"), dtype=float)
            for sigma in (0.7, 1.0, 1.4):
                p = gaussian_filter(arr, sigma)
                gx = np.gradient(p, axis=1)
                gy = np.gradient(p, axis=0)

                def ext(v, start, end, offset, mode):
                    i = start + int(mode(v[start - offset:end + 1 - offset]))
                    return i, round(float(v[i - offset]), 2)

                for shift in (-1, 0, 1):
                    for y, x in A3:
                        row = p[y + shift - 175]
                        g = gx[y + shift - 175]
                        a = ext(row, x - 5, x + 5, 876, np.argmin)
                        l = ext(g, a[0] - 8, a[0] - 1, 876, np.argmin)
                        r = ext(g, a[0] + 1, a[0] + 8, 876, np.argmax)
                        writer.writerow((label, "A3", y, x, shift, sigma, *a, *l, *r))
                    for x, y in D4:
                        g = gy[:, x + shift - 876]
                        a = ext(g, y - 3, y + 3, 175, np.argmax)
                        l = ext(g, a[0] - 10, a[0] - 2, 175, np.argmin)
                        r = ext(g, a[0] + 4, a[0] + 16, 175, np.argmin)
                        writer.writerow((label, "D4", x, y, shift, sigma, *a, *l, *r))


if __name__ == "__main__":
    run(*sys.argv[1:])
