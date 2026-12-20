"""List all strong local extrema rather than joining unrelated peaks."""
import csv
import sys
import numpy as np
from PIL import Image, ImageDraw
from lote_planos_1015 import lum, registered, asim
from anclas_reconstruccion_pos1036 import derivative

ZONES = {
    "A2": ("y", range(297, 309), 1094, 1116, (1092, 294, 1119, 312)),
    "A3": ("y", range(335, 355), 1051, 1078, (1049, 331, 1081, 357)),
    "B3": ("x", range(1150, 1165), 323, 354, (1147, 320, 1169, 357)),
}

def run(original, retained, candidate, prefix):
    images = [registered(original)]
    images += [np.asarray(Image.open(p).convert("RGB"), float) for p in (retained, candidate)]
    assert all(im.shape == (259, 434, 3) for im in images)
    labels = ("ref", "992", "1037")
    with open(prefix+".csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("id", "axis", "station", "frame", "sigma", "cross_position", "gradient"))
        for key, (axis, stations, lo, hi, _) in ZONES.items():
            for station in stations:
                for name, image in zip(labels, map(lum, images)):
                    for sigma in (.8, 1.4):
                        g = derivative(image, axis, station, lo, hi, sigma)
                        for i in range(1, hi-lo):
                            extreme = g[i-1] < g[i] > g[i+1] if g[i] > 0 else g[i-1] > g[i] < g[i+1]
                            if abs(g[i]) >= 3 and extreme:
                                writer.writerow((key, axis, station, name, sigma, lo+i+.5, round(g[i], 3)))
    board = Image.new("RGB", (832, 570), "#f0e5d7")
    draw = ImageDraw.Draw(board)
    for n, (key, (*_, (x0,y0,x1,y1))) in enumerate(ZONES.items()):
        for i, fr in enumerate([*images, .5*(images[0]+images[-1])]):
            crop = asim(fr[y0-175:y1-175, x0-876:x1-876])
            crop = crop.resize((crop.width*4,crop.height*4), Image.Resampling.NEAREST)
            board.paste(crop, (208*i+6, 190*n+25))
            draw.text((208*i+6,190*n+7), key+" "+(*labels,"overlay 50%")[i], fill="black")
    board.save(prefix+".jpg", quality=89, optimize=True)

if __name__ == "__main__":
    run(*sys.argv[1:])
