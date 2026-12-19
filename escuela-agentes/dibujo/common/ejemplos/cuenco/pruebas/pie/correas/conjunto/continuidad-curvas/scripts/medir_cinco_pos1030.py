"""Measure contour turns missed by 1030 at fixed normal windows."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'retained':np.array(Image.open(retained).convert('RGB'),float),
            'trial1030':np.array(Image.open(trial).convert('RGB'),float)}
    windows=[('B3',0,[1169,1171,1173,1175,1177,1179],350,375,[(355,362),(363,371)]),
             ('B4',0,[1209,1211,1212,1214,1216,1218],340,359,[(343,350),(350,356)]),
             ('C2',0,[1216,1218,1220,1222,1224,1227],226,248,[(229,237),(237,245)]),
             ('C4',1,[228,230,232,233,235,237],1254,1270,[(1257,1262),(1262,1267)]),
             ('D2',1,[312,314,316,318,320,322],1272,1291,[(1276,1281),(1281,1287)])]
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
