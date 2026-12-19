"""Measure longitudinal joins separately from previously adjusted normal profiles."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'retained':np.array(Image.open(retained).convert('RGB'),float),
            'trial1030':np.array(Image.open(trial).convert('RGB'),float)}
    windows=[('A2',[295,297,299,302,304,306],1092,1140,[(1095,1110),(1111,1128),(1129,1137)]),
             ('D5',[257,259,261,263,265,267],1245,1277,[(1252,1261),(1262,1268),(1269,1274)])]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','y','sigma','window','min_x','min_step','max_x','max_step'])
        for name,img in inputs.items():
            a=lum(img)
            for zone,ys,left,right,ranges in windows:
                xs=np.arange(left,right)+.5
                for y in ys:
                    p=a[y-175,left-876:right-876+1]
                    for s in [.6,1.0,1.4]:
                        d=np.diff(gaussian_filter1d(p,s))
                        for lo,hi in ranges:
                            k=np.flatnonzero((xs>=lo)&(xs<=hi))
                            i,j=k[d[k].argmin()],k[d[k].argmax()]
                            w.writerow([zone,name,y,s,f'{lo}:{hi}',xs[i],round(d[i],3),xs[j],round(d[j],3)])
if __name__=='__main__':run(*sys.argv[1:])
