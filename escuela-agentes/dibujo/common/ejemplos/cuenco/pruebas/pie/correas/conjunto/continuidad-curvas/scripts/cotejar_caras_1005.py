"""Fixed registered probes. Usage: python cotejar_caras_1005.py ORIGINAL 999 1004 1005 OUT"""
from pathlib import Path
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

def numbers(im):
    assert im.size==(434,259)
    z=gaussian_filter(np.asarray(im.convert('L'),dtype=float),1)
    def h(x,y):return float(np.median(z[y-175,x-877:x-874]))
    def v(x,y):return float(np.median(z[y-176:y-173,x-876]))
    def rise(x0,x1,y):
        return float(np.maximum(np.diff(z[y-175,x0-876:x1-875]),0).sum())
    def xcrest(a,b,y):
        return a+int(np.argmax(z[y-175,a-876:b+1-876]))
    return [
        ('A2','crest-to-trough at x1054',v(1054,241)-v(1054,249)),
        ('A3','secondary rise x1055..1061 at y346',rise(1055,1061,346)),
        ('A3','secondary rise x1055..1061 at y350',rise(1055,1061,350)),
        ('A5','root-to-shadow at x1070',v(1070,383)-v(1070,389)),
        ('B1','entry face to shadow at x1117',v(1117,304)-v(1117,311)),
        ('B4','seat horizontal gradient at y349 x1203',abs(h(1204,349)-h(1202,349))/2),
        ('C2','lip face to shadow at x1202',v(1202,224)-v(1202,230)),
        ('C3','cord crest at y247 (px)',xcrest(1228,1236,247)),
        ('C3','right fall at y247',h(1231,247)-h(1236,247)),
        ('C4','interior vertical seam x1268 y217..220',v(1268,220)-v(1268,217)),
        ('D4','entry x1254..1258 at y330',h(1258,330)-h(1254,330)),
        ('D5','skin rise x1255..1260 at y274',h(1260,274)-h(1255,274)),
    ]

def main(orig,base,control,study,out):
    inputs=(read_ref(orig),Image.open(base),Image.open(control),Image.open(study))
    with Path(out).open('w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(('id','metric','reference','999','1004','1005'))
        for rows in zip(*(numbers(x) for x in inputs)):
            writer.writerow((*rows[0][:2],*(round(r[2],2) for r in rows)))

if __name__=='__main__':
    main(*sys.argv[1:])
