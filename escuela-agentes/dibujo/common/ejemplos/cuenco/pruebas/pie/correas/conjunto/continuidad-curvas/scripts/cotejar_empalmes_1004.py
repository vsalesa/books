"""Reproduce the 1004 diagnostics: ORIGINAL 999 1003 1004 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

def numbers(im):
    assert im.size==(434,259)
    z=gaussian_filter(np.asarray(im.convert("L"),dtype=float),1)
    gx=np.gradient(z,axis=1); gy=np.gradient(z,axis=0)
    def xg(y,a,b,mode):
        q=gx[y-175,a-876:b+1-876]; i=int(mode(q))
        return q[i],a+i
    def yg(x,a,b,mode):
        q=gy[a-175:b+1-175,x-876]; i=int(mode(q))
        return q[i],a+i
    def m(x,y):
        return float(np.median(z[y-175,x-877:x-874]))
    return [
        ("A2","light gap rise x1068 y259..266","Y/px",yg(1068,259,266,np.argmax)[0]),
        ("A3","secondary rise at y346","Y/px",xg(346,1055,1061,np.argmax)[0]),
        ("A5","left shoulder drop y392 x1061..1067","Y/px",xg(392,1061,1067,np.argmin)[0]),
        ("B1","leather flank x1125 y304..312","Y/px",yg(1125,304,312,np.argmin)[0]),
        ("B4","entry cross gradient at x1203","Y/px",np.max(np.abs(gx[346-175:352-175,1203-876]))),
        ("C2","lip drop x1210 y227..234","Y/px",yg(1210,227,234,np.argmin)[0]),
        ("C3","front to cord contrast x1233 y240 minus y244","Y",m(1233,240)-m(1233,244)),
        ("C4","exterior transition at y224","px",xg(224,1264,1284,np.argmax)[1]),
        ("D4","seat entry y330 x1258 minus x1254","Y",m(1258,330)-m(1254,330)),
        ("D5","skin drop y268 x1255 minus x1262","Y",m(1255,268)-m(1262,268)),
    ]
def run(original,base,old,trial,out):
    inputs=[read_ref(original),Image.open(base),Image.open(old),Image.open(trial)]
    rows=list(zip(*(numbers(im) for im in inputs)))
    with open(out,"w",newline="") as stream:
        writer=csv.writer(stream);writer.writerow(("id","metric","unit","original","999","1003","1004"))
        for r in rows:
            writer.writerow((*r[0][:3],*(round(float(x[3]),2) for x in r)))
if __name__=="__main__":
    run(*sys.argv[1:])
