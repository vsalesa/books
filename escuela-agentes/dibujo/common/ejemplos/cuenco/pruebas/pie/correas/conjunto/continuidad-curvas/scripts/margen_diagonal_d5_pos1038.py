"""Numerical D5 feasibility check; no drawing saved or applied."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares
from lote_planos_1015 import ease,lum,registered

def run(original,retained,trial,out):
    r,b,t=[lum(v) for v in (registered(original),
           np.asarray(Image.open(retained).convert("RGB"),float),
           np.asarray(Image.open(trial).convert("RGB"),float))]
    xx=np.arange(1249,1273)
    yy=np.arange(259,279)
    x,y=np.meshgrid(xx,yy)
    r,b,t=[v[np.ix_(yy-175,xx-876)] for v in (r,b,t)]
    # The change of plane ends diagonally; increasing x makes the return earlier.
    end=274.0-.25*(x-1259)
    shape=ease((x-1255)/4)*ease((1264-x)/2)*ease((y-263)/4)*ease((end-y)/4)
    shape[(x>=1264)|(x<=1255)|(y<=263)]=0
    assert np.max(shape)>0 and not shape[:,xx>=1264].any()
    assert np.array_equal(b[:,xx>=1264],t[:,xx>=1264])

    def features(v,s):
        l=np.median(v[:,xx<=1254],axis=1)
        n=np.median(v[:,(xx>=1260)&(xx<=1263)],axis=1)
        value=gaussian_filter1d(n-l,s)
        return value,np.diff(value)

    def loss(a):
        u=b+a[0]*shape
        all_values=[]
        for s in (.8,1.4):
            q,d=features(u,s)
            qr,dr=features(r,s)
            # Fit only the interior rows, keep the actual drop and upper shadow untouched.
            all_values.extend((q-qr)[(yy>=266)&(yy<=270)]*.25)
            all_values.extend((d-dr)[(yy[:-1]>=266)&(yy[:-1]<=272)])
        return np.asarray(all_values)

    amp=float(least_squares(loss,[8.],bounds=(0.,32.)).x[0])
    modeled=b+amp*shape
    assert np.array_equal(modeled[:,xx>=1264],b[:,xx>=1264])
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("frame","amplitude","sigma","y","skin_relative","longitudinal_step","left_of_shadow_cross_step"))
        for k,img in (("ref",r),("992",b),("1038",t),("numeric_only",modeled)):
            for s in (.8,1.4):
                v,d=features(img,s)
                for yr in range(265,274):
                    i=yr-yy[0]
                    profile=np.median(img[i-1:i+2],axis=0)
                    g=np.diff(gaussian_filter1d(profile,s))
                    writer.writerow((k,round(amp,3) if k=="numeric_only" else 0,s,yr,
                                     round(v[i],3),round(d[i],3),round(g[1263-xx[0]],3)))

if __name__=="__main__":
    run(*sys.argv[1:])
