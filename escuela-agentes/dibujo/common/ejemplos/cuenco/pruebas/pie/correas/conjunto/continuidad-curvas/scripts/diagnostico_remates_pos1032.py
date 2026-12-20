"""Audit signed changes through two failed joins without rendering."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1032':np.array(Image.open(trial).convert('RGB'),float)}
    windows=[('A4',[1114,1116,1118,1120,1122,1124],331,354,[(336,343),(344,351)]),
             ('D4',[1234,1236,1238,1240,1242,1244,1246],325,356,[(329,338),(339,346),(346,351)])]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','x','sigma','window','darkest_step_at','darkest_step','lightest_step_at','lightest_step','net_change'])
        for name,img in inputs.items():
            a=lum(img)
            for zone,ks,lo,hi,ranges in windows:
                xs=np.arange(lo,hi)+.5
                for k in ks:
                    p=a[lo-175:hi-175+1,k-876]
                    for s in [.6,1.0,1.4]:
                        a1=gaussian_filter1d(p,s)
                        d=np.diff(a1)
                        for left,right in ranges:
                            ids=np.flatnonzero((xs>=left)&(xs<=right))
                            i,j=ids[d[ids].argmin()],ids[d[ids].argmax()]
                            w.writerow([zone,name,k,s,f'{left}:{right}',xs[i],round(d[i],3),xs[j],round(d[j],3),round(d[ids].sum(),3)])
if __name__=='__main__':run(*sys.argv[1:])
