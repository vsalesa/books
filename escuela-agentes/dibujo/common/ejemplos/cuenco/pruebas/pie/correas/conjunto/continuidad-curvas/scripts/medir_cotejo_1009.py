"""Fixed diagnostics on reference, 1008 and 1009; run from the lot script directory."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1009 import registered
def rgb(p):return np.asarray(Image.open(p).convert("RGB"),float)
def rows(original,base,study):
    yield ["zone","signal","reference","1008","1009"]
    ims=[gaussian_filter(a@[.2126,.7152,.0722],.8) for a in (registered(original),rgb(base),rgb(study))]
    for k,label,coords in [
        ("A1","contact x975, 305-298",[(975,305,1),(975,298,-1)]),
        ("A3","outer rise y346, 1071-1067",[(1071,346,1),(1067,346,-1)]),
        ("A4","right plane minus inner y373",[(i,373,.2) for i in range(1118,1123)]+[(i,373,-.2) for i in range(1110,1115)]),
        ("A5","rim minus valley x1068, y400-393",[(1068,400,1),(1068,393,-1)]),
        ("B4","band minus support x1205, y352-364",[(1205,352,1),(1205,364,-1)]),
        ("C2","lip slope x1208, y233-228",[(1208,233,1),(1208,228,-1)]),
        ("C3","front flank y234, x1234-1239",[(1234,234,1),(1239,234,-1)]),
        ("C4","inner rise x1264 y226-221",[(1264,226,1),(1264,221,-1)]),
        ("D4","rise x1253 y336-329",[(1253,336,1),(1253,329,-1)]),
        ("D5","skin bend at x1264, y274",[(1264,274,1),(1264,270,-.5),(1264,278,-.5)])]:
        yield [k,label,*(round(sum(float(im[y-175,x-876])*w for x,y,w in coords),1) for im in ims)]
if __name__=="__main__":csv.writer(sys.stdout,lineterminator="\n").writerows(rows(*sys.argv[1:]))
