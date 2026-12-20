"""Audit where each correction can act; no candidate pixels are produced."""
import csv
import sys
from scipy.ndimage import distance_transform_edt
from lote_planos_1015 import X, Y
from verificar_controles_pos1035 import MASKS

# Conservative boxes, inclusive. These are envelopes, not painting masks.
BOXES = {
    "A1": (1008, 294, 1040, 306),
    "A2": (1097, 298, 1111, 308),
    "A3": (1054, 339, 1073, 355),
    "A4": (1107, 334, 1125, 349),
    "B4": (1203, 339, 1220, 355),
    "C3": (1238, 208, 1253, 220),
    "C4": (1255, 181, 1266, 201),
    "D2": (1276, 272, 1289, 284),
    "D3": (1271, 287, 1282, 294),
    "D5": (1255, 263, 1263, 273),
}
GUARDS = {
    **MASKS,
    "C4_upper_outer": (X >= 1267) & (Y >= 180) & (Y <= 204),
    "A4_preserved_exit": (X >= 1106) & (X <= 1126) & (Y >= 350) & (Y <= 353),
    "D2_outer": (X >= 1290) & (Y >= 272) & (Y <= 284),
}

def rectangle(box, halo=0):
    a,b,c,d=box
    return (X>=a-halo)&(X<=c+halo)&(Y>=b-halo)&(Y<=d+halo)

def rows():
    assert len(BOXES)==10
    for radius in (0, 1, 2):
        boxes={k:rectangle(v, radius) for k,v in BOXES.items()}
        for k,m in boxes.items():
            d=distance_transform_edt(~m)
            targets=[(g,v) for g,v in GUARDS.items()]
            targets += [(q,boxes[q]) for q in list(boxes)[list(boxes).index(k)+1:]]
            for q,v in targets:
                yield radius,k,q,int((m&v).sum()),round(float(d[v].min()),3)

if __name__ == "__main__":
    with open(sys.argv[1],"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("room_px","id","other_or_guard","shared_pixels","min_distance_px"))
        w.writerows(rows())
