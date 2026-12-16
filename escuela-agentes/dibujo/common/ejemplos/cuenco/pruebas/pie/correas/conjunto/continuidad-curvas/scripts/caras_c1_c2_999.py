"""Diagnostic only: python caras.py ORIGINAL 999 1001 OUTPUT.csv"""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter1d
R={'C1':(range(1146,1174,3),[1146,1170],[181,193],-1),
   'C2':(range(1176,1222,3),[1176,1194,1218],[222,229,237],1)}
def run(original,base,trial,out):
    raw=np.array(Image.open(original).convert('RGB'))
    y,x=np.indices((259,434),dtype=float)
    a=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],a,order=1) for k in range(3)],-1))
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('id','image','x','nominal_y','sigma','peak_y','peak_strength','far_upper','near_upper','near_lower','far_lower','peak_div_far_step','near_upper_minus_far_upper'))
        for label,z in zip(('original','999','1001'),(o,Image.open(base),Image.open(trial))):
            assert z.size==(434,259)
            g=np.array(z.convert('L'),dtype=float)
            for key,(xs,xx,yy,sign) in R.items():
                for x in xs:
                    y=int(round(float(np.interp(x,xx,yy))))
                    v=np.median(g[:,x-878:x-873],axis=1)
                    for sig in (.85,1.3,1.7):
                        arr=gaussian_filter1d(v,sig)
                        d=np.gradient(arr)*sign
                        lo=max(2,y-6-175);hi=y+7-175
                        k=int(np.argmax(d[lo:hi]))+lo
                        if k<6 or k in (lo,hi-1):
                            w.writerow((key,label,x,y,sig,k+175,'','','','','','',''))
                            continue
                        before,near1,near2,after=[float(np.median(v[k+i:k+j])) for i,j in [(-6,-3),(-3,-1),(2,4),(4,7)]]
                        ratio=d[k]/(sign*(after-before)) if sign*(after-before)>8 else np.nan
                        w.writerow((key,label,x,y,sig,k+175,*[round(float(e),3) for e in (d[k],before,near1,near2,after,ratio,near1-before)]))
if __name__=='__main__':run(*sys.argv[1:])
