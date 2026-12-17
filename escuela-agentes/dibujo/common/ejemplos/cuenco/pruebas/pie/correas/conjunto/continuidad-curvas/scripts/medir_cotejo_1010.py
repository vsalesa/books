"""Fixed luminance diagnostic; does not decide full-foot acceptance."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1009 import registered
def rgb(p):return np.asarray(Image.open(p).convert("RGB"),float)
def rows(original,base,study):
    yield ["zone","signal","reference","1009","1010"]
    imgs=[gaussian_filter(a@[.2126,.7152,.0722],.8) for a in (registered(original),rgb(base),rgb(study))]
    for k,label,coords in [
        ("A1","contact x955, y313-303",[(955,313,1),(955,303,-1)]),
        ("A3","right rise y333, x1067-1063",[(1067,333,1),(1063,333,-1)]),
        ("A4","receiver rise y360, x1119-1114",[(1119,360,1),(1114,360,-1)]),
        ("A5","lateral rim x1060, y400-392",[(1060,400,1),(1060,392,-1)]),
        ("B4","support x1206, y360-352",[(1206,360,1),(1206,352,-1)]),
        ("C2","left shoulder x1202, y227-223",[(1202,227,1),(1202,223,-1)]),
        ("C3","return y236, x1240-1242",[(1240,236,1),(1242,236,-1)]),
        ("C4","inside entry x1258, y226-221",[(1258,226,1),(1258,221,-1)]),
        ("D4","distal receiver x1265, y341-333",[(1265,341,1),(1265,333,-1)]),
        ("D5","skin y270, x1260-1256",[(1260,270,1),(1256,270,-1)])]:
        yield [k,label,*(round(sum(float(im[y-175,x-876])*w for x,y,w in coords),1) for im in imgs)]
if __name__=="__main__":csv.writer(sys.stdout,lineterminator="\n").writerows(rows(*sys.argv[1:]))
