"""Measure connected transitions on registered original, retained 992 and study 1022."""
import csv, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import registered,lum

def profile(luma, axis, k, lo, hi):
    # Three tangent samples suppress coherent grain less than a wide patch does.
    a=(luma[k-175-1:k-175+2,lo-876:hi-876+1] if axis=='x'
       else luma[lo-175:hi-175+1,k-876-1:k-876+2].T)
    return gaussian_filter1d(np.median(a,axis=0),.8)

def main():
    a,b,c=sys.argv[1:4]
    imgs=[registered(a),*[np.asarray(Image.open(x).convert('RGB'),float) for x in (b,c)]]
    rows=[('D4','y',x,337,376) for x in (1239,1242,1245,1251,1257,1263,1269)]
    rows += [('C4','x',y,1258,1285) for y in (215,219,222,225,229,232,235)]
    w=csv.writer(sys.stdout)
    w.writerow(['id','axis','fixed','position','original','992','1022'])
    for n,axis,k,lo,hi in rows:
        values=[profile(lum(im),axis,k,lo,hi) for im in imgs]
        for x,*d in zip(range(lo,hi+1),*values):
            w.writerow([n,axis,k,x,*[round(float(z),1) for z in d]])
if __name__=='__main__':main()
