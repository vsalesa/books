"""Diagnostic only; does not alter the study. Python 3 + NumPy, Pillow and SciPy.
Usage: python sondas_uniones_987.py ORIGINAL.png PIE_CURVAS_B2_D5_ESTUDIO.png OUTPUT_DIR
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter1d, map_coordinates
from scipy.signal import find_peaks

ORIGIN = (876, 175)
# Per group: scanning axis, fixed stations, range along scanning axis, crop in global coordinates.
GROUPS = {
    'B1': ('y', range(1104, 1117, 3), (295, 322), (1083, 280, 1141, 333)),
    'B3': ('y', range(1140, 1153, 3), (308, 335), (1128, 297, 1172, 346)),
    'B4': ('y', range(1180, 1193, 3), (336, 363), (1162, 321, 1218, 373)),
    'D1': ('x', range(244, 257, 3), (1253, 1300), (1247, 228, 1305, 270)),
    'D3': ('x', range(292, 305, 3), (1250, 1292), (1244, 279, 1305, 320)),
}

def main(original, study, destination):
    out = Path(destination)
    out.mkdir(parents=True, exist_ok=True)
    b = Image.open(study).convert('RGB')
    assert b.size == (434, 259)
    y, x = np.indices((b.height, b.width), dtype=float)
    raw = np.asarray(Image.open(original).convert('RGB'))
    m = (237.47354 + 1.32193154*y + .03077790*x, 1222.65518 + 1.3210791*x - .03008875*y)
    o = Image.fromarray(np.stack([map_coordinates(raw[..., k], m, order=1) for k in range(3)], -1))
    ox, oy = ORIGIN
    names = ('Original', '987', 'Original / 987 (50%)')
    imgs = (o, b, Image.blend(o, b, .5))
    font = ImageFont.truetype('DejaVuSans.ttf', 16)
    canvas = Image.new('RGB', (840, 1030), '#f3efe6')
    draw = ImageDraw.Draw(canvas)
    with (out / 'sondas_uniones_987.csv').open('w', newline='') as fp:
        w = csv.writer(fp)
        w.writerow(('id','image','scan_axis','station_px','sigma','rank','coordinate_px','signed_gradient'))
        for row, (key, (axis, stations, (lo, hi), box)) in enumerate(GROUPS.items()):
            left, top, right, bottom = box
            for col, (name, im) in enumerate(zip(names, imgs)):
                xp, yp = 10 + col*278, 7+row*204
                draw.text((xp, yp), key + '  |  ' + name, font=font, fill='#222222')
                p = im.crop((left-ox, top-oy, right-ox, bottom-oy)).resize(
                    (3*(right-left), 3*(bottom-top)), Image.Resampling.BICUBIC)
                guides = ImageDraw.Draw(p)
                for v in stations:
                    ab = ((v-left)*3,(lo-top)*3,(v-left)*3,(hi-top)*3) if axis=='y' else (
                        (lo-left)*3,(v-top)*3,(hi-left)*3,(v-top)*3)
                    guides.line(ab, fill='#00b7c8', width=1)
                canvas.paste(p, (xp,yp+25))
                if col==2:
                    continue
                a = np.asarray(im) @ np.array([.213,.715,.072])
                for v in stations:
                    band = a[lo-oy:hi+1-oy,v-ox-1:v-ox+2] if axis=='y' else a[v-oy-1:v-oy+2,lo-ox:hi+1-ox]
                    for s in (1., 1.5):
                        g = gaussian_filter1d(band.mean(1 if axis=='y' else 0), s, order=1)
                        pks = sorted(find_peaks(abs(g))[0], key=lambda i:-abs(g[i]))[:3]
                        for rank, i in enumerate(pks, 1):
                            w.writerow((key,name,axis,v,s,rank,int(i+lo),round(float(g[i]),2)))
    canvas.save(out / 'SONDAS_UNIONES_987.jpg', quality=89)

if __name__ == '__main__':
    main(*sys.argv[1:])
