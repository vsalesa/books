"""Audit the untouched upper C4 fold and the forward D4 support."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def run(original,retained,out):
    inputs={'reference':registered(original),'retained':np.array(Image.open(retained).convert('RGB'),float)}
    windows=[('C4',1,[186,189,192,195,198,201],1253,1278,[(1256,1265),(1265,1277)]),
             ('D4',0,[1230,1234,1238,1242,1246,1250],323,354,[(329,338),(339,347),(347,352)])]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','station','sigma','window','min_at','min_step','max_at','max_step'])
        for name,img in inputs.items():
            a=lum(img)
            for zone,axis,ks,left,right,ranges in windows:
                xs=np.arange(left,right)+.5
                for k in ks:
                    p=a[left-175:right-175+1,k-876] if axis==0 else a[k-175,left-876:right-876+1]
                    for s in [.6,1.0,1.4]:
                        d=np.diff(gaussian_filter1d(p,s))
                        for lo,hi in ranges:
                            ids=np.flatnonzero((xs>=lo)&(xs<=hi))
                            i,j=ids[d[ids].argmin()],ids[d[ids].argmax()]
                            w.writerow([zone,name,k,s,f'{lo}:{hi}',xs[i],round(d[i],3),xs[j],round(d[j],3)])
if __name__=='__main__':run(*sys.argv[1:])
