"""Measure both sides of the C2 join and the far D4 support, without editing pixels."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1032':np.array(Image.open(trial).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['zone','source','station','sigma','start','end','mean','net','min_step_at','min_step','max_step_at','max_step'])
        for name,img in inputs.items():
            a=lum(img)
            for zone,stations,lo,hi,ranges in [
                ('C2',[235,237,239,241,243,245],1219,1238,[(1224,1229),(1229,1231),(1232,1236)]),
                ('D4',[1234,1236,1238,1240,1242,1244,1246,1248],340,364,[(346,351),(351,355),(355,360)])]:
                for k in stations:
                    raw=a[k-175,lo-876:hi-876+1] if zone=='C2' else a[lo-175:hi-175+1,k-876]
                    for s in [.6,1.,1.4]:
                        p=gaussian_filter1d(raw,s)
                        for l,r in ranges:
                            v=p[l-lo:r-lo+1];d=np.diff(v)
                            i,j=int(d.argmin()),int(d.argmax())
                            w.writerow([zone,name,k,s,l,r,round(float(v.mean()),3),round(float(v[-1]-v[0]),3),l+i+.5,round(float(d[i]),3),l+j+.5,round(float(d[j]),3)])
if __name__=='__main__':run(*sys.argv[1:])
