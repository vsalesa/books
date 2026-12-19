"""Audit two failed joins without rendering new art."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def run(original,retained,trial,out):
    inputs={'reference': registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1031':np.array(Image.open(trial).convert('RGB'),float)}
    windows=[('A4','normal',[335,338,341,344,347,349,350,351],1106,1127,[(1110,1117),(1118,1124)]),
             ('C2','along',[235,237,239,241,243],1212,1235,[(1215,1221),(1223,1231)])]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','axis','source','station','sigma','window','darkest_step_at','darkest_step','lightest_step_at','lightest_step','cross180'])
        for name,img in inputs.items():
            a=lum(img)
            for zone,axis,ks,lo,hi,ranges in windows:
                xs=np.arange(lo,hi)+.5
                for k in ks:
                    p=a[k-175,lo-876:hi-876+1]
                    for s in [.6,1.0,1.4]:
                        a1=gaussian_filter1d(p,s)
                        d=np.diff(a1)
                        for left,right in ranges:
                            ids=np.flatnonzero((xs>=left)&(xs<=right))
                            i,j=ids[d[ids].argmin()],ids[d[ids].argmax()]
                            cross=[round(lo+t+float((180-a1[t])/d[t]),3) for t in ids if a1[t]<180<=a1[t+1]]
                            w.writerow([zone,axis,name,k,s,f'{left}:{right}',xs[i],round(d[i],3),xs[j],round(d[j],3),' '.join(map(str,cross))])
if __name__=='__main__':run(*sys.argv[1:])
