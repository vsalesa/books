"""Measure four independent strap sections outside the 1031 footprints."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def run(original,retained,out):
    inputs={'reference':registered(original),'retained':np.array(Image.open(retained).convert('RGB'),float)}
    windows=[('A3',1,[314,317,320,323,326],1045,1079,[(1055,1065)]),
             ('B1',0,[1147,1149,1151,1153,1155],307,333,[(319,325),(326,332)]),
             ('C1',0,[1172,1175,1178,1181,1184,1187],208,230,[(213,222),(218,228)]),
             ('D1',1,[238,241,244,247,250],1266,1291,[(1267,1272),(1273,1284)])]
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
