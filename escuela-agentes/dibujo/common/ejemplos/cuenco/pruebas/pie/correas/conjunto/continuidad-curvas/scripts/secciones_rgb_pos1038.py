"""Reconstruct RGB cross-sections from retained anchors; never emit a raster."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered
from perfil_anclado import collared_profile

PLANS={
 "A4": ([(339,1118.5),(340,1119.5),(342,1119.5),(344,1119.5),(346,1120.5)],
        1106,1126,3,1.15,1,(1110,1115),(1117,1122)),
 "C4": ([(188,1262.5),(190,1263.5),(192,1263.0),(194,1263.5),(196,1263.5)],
        1255,1267,2,1.05,-1,(1258,1261),(1262,1264)),
}

def rgb_profile(x,v,left,right,center,collar,width,sign):
    out=np.stack([collared_profile(x,v[:,i],left,right,center,collar=collar,
                                  width=width,sign=sign) for i in range(3)],axis=1)
    if np.min(out)<0 or np.max(out)>255:
        raise ValueError("outside_rgb_range")
    assert np.array_equal(out[(x<=left)|(x>=right)],v[(x<=left)|(x>=right)])
    return out

def run(original,retained,candidate,out):
    base=np.asarray(Image.open(retained).convert("RGB"),float)
    last=np.asarray(Image.open(candidate).convert("RGB"),float)
    ref=registered(original)
    assert base.shape==last.shape==ref.shape==(259,434,3)
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("id","y","frame","sigma","status","luminance_peak","old_mass","target_mass","chroma_old_mass","chroma_target_mass"))
        for k,(rows,left,right,collar,width,sign,old,target) in PLANS.items():
            x=np.arange(left-5,right+6)
            for y,center in rows:
                a=[np.median(im[y-176:y-173,x-876],axis=0) for im in (ref,base,last)]
                status="feasible"
                try:
                    a.append(rgb_profile(x,a[1],left,right,center,collar,width,sign))
                except ValueError as e:
                    status=str(e)
                for name,p in zip(("ref","992","1038","modeled"),a):
                    for sigma in (.8,1.4):
                        lo=x[:-1]+.5
                        g=sign*np.diff(gaussian_filter1d(lum(p),sigma))
                        c=np.abs(np.diff(gaussian_filter1d(p[:,0]-p[:,2],sigma)))
                        masks=[(lo>=lo0)&(lo<=hi0) for lo0,hi0 in (old,target)]
                        m=(lo>=left)&(lo<=right)
                        writer.writerow((k,y,name,sigma,status,lo[m][np.argmax(g[m])],
                                         *[round(np.maximum(g[z],0).sum(),3) for z in masks],
                                         *[round(c[z].sum(),3) for z in masks]))

if __name__=="__main__":
    run(*sys.argv[1:])
