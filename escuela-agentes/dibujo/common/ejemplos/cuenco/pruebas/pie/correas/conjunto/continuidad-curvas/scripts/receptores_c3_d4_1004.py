"""Measure registered C3, D4 and D5 transects; makes no image edits.
Usage: python receptores_c3_d4_1004.py ORIGINAL 999 1004 OUT.csv
"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

def run(original, base, candidate, output):
    with open(output, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("image", "zone", "row", "dy", "sigma", "metric", "value"))
        for label, im in (("original", read_ref(original)), ("999", Image.open(base)),
                          ("1004", Image.open(candidate))):
            assert im.size == (434, 259)
            src = np.asarray(im.convert("L"), dtype=float)
            for sigma in (0.7, 1.0, 1.4):
                z = gaussian_filter(src, sigma)
                for key, rows in (("C3", (238, 241, 244, 247, 250)),
                                  ("D4", (326, 328, 330, 332, 334)),
                                  ("D5", (264, 266, 268, 270, 272, 274))):
                    for y in rows:
                        for dy in (-1, 0, 1):
                            v = z[y + dy - 175]
                            def value(x):
                                return np.median(v[x-877:x-874])
                            if key == "C3":
                                x = 1228 + np.argmax(v[1228-876:1237-876])
                                metrics = {"crest_x": x,
                                           "crest_to_right": v[x-876] - value(x+4),
                                           "fixed_right_delta": value(1231) - value(1236)}
                            elif key == "D4":
                                a, b, c = map(value, (1254, 1258, 1263))
                                metrics = {"entry": b-a, "middle": c-b}
                            else:
                                a, b, c = map(value, (1255, 1262, 1269))
                                metrics = {"outer_skin": a-b, "contact": b-c}
                            for metric, val in metrics.items():
                                writer.writerow((label,key,y,dy,sigma,metric,round(float(val),2)))

if __name__ == "__main__":
    run(*sys.argv[1:])
