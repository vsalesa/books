"""Measure D2's right flank, without modifying the retained image."""
import csv
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d

from lote_planos_1015 import lum, registered


def crossings(row, lo, hi, levels):
    for level in levels:
        hits = [x + (level - row[x-876])/(row[x-875] - row[x-876])
                for x in range(lo, hi)
                if row[x-876] < level <= row[x-875]]
        yield hits


def main(original, retained, output):
    images = [lum(registered(original)), lum(np.asarray(Image.open(retained).convert("RGB"), float))]
    with open(output, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["y", "level", "ref_crossings", "retained_crossings",
                         "retained_minus_ref_if_unique", "ref_max_slope_x", "retained_max_slope_x"])
        for y in range(294, 321):
            rows = [gaussian_filter1d(a[y-175], 0.9) for a in images]
            lo, hi = 1279, 1306
            slopes = [lo + int(np.argmax(np.diff(row[lo-876:hi-875]))) + .5 for row in rows]
            levels = (190, 200, 210, 220, 230)
            for level, ref, base in zip(levels, *(crossings(row, lo, hi, levels) for row in rows)):
                dx = round(base[0] - ref[0], 2) if len(ref) == len(base) == 1 else ""
                writer.writerow([y, level, ";".join(f"{p:.2f}" for p in ref),
                                 ";".join(f"{p:.2f}" for p in base), dx, *slopes])


if __name__ == "__main__":
    main(*sys.argv[1:])
