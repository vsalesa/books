"""D5 section feasibility only. Fit slopes concurrently; do not export a drawing."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares, minimize, LinearConstraint
from lote_planos_1015 import ease, lum, registered

XS=np.arange(1249,1273)
YS=np.arange(259,279)
ROWS=np.arange(265,274)

def metrics(img,sigma):
    near=np.mean(img[:,11:15],axis=1)-np.mean(img[:,:6],axis=1)
    near=gaussian_filter1d(near,sigma)
    lateral=np.diff(gaussian_filter1d(img,sigma,axis=1),axis=1)
    loc=ROWS-YS[0]
    return np.array([near[loc],np.diff(near)[loc],lateral[loc,14]])

def run(original,retained,out):
    r,b=[lum(v)[np.ix_(YS-175,XS-876)] for v in (registered(original),
           np.asarray(Image.open(retained).convert("RGB"),float))]
    x,y=np.meshgrid(XS,YS)
    shape=ease((x-1255)/4)*ease((1264-x)/2)*ease((y-263)/4)*ease((274-.25*(x-1259)-y)/4)
    # Three longitudinal windows and independent falloff before the protected shadow.
    basis=[shape*np.exp(-((y-j)/2.8)**2)*k for j in (266,269,272)
           for k in (ease((1263-x)/3),ease((x-1258)/4))]
    scales=(.8,1.4)
    def build(a):
        return b+np.tensordot(a,basis,axes=1)
    def loss(a,lateral):
        img=build(a)
        d=np.array([metrics(img,s)-metrics(r,s) for s in scales])
        # Do not train on odd rows or validation scales.
        idx=(ROWS%2==0)&(ROWS>=266)&(ROWS<=272)
        d=d[:,:,idx]
        return np.r_[d[:,0].ravel()*.23,d[:,1].ravel(),
                     lateral*d[:,2].ravel(),.04*a]
    fits={"longitudinal":build(least_squares(loss,[4]*6,bounds=(0,35),args=(0,)).x),
          "joint":build(least_squares(loss,[4]*6,bounds=(0,35),args=(2,)).x)}
    # Hold the visible lateral seam within one luminance unit of reference
    # at the previously failed row, in the two fitting scales.
    def seam(img):
        return np.array([metrics(img,s)[2,5] for s in scales])
    bb=seam(b)
    mat=np.column_stack([seam(b+u)-bb for u in basis])
    goal=seam(r)-bb
    q=minimize(lambda a: np.sum(loss(a,2)**2),[4.]*6,method="SLSQP",
               bounds=[(0,35)]*6,
               constraints=[LinearConstraint(mat,goal-1,goal+1)],
               options={"ftol":1e-10,"maxiter":300})
    if not q.success or np.max(np.abs(seam(build(q.x))-seam(r)))>1.00001:
        raise RuntimeError(q.message)
    fits["bounded"]=build(q.x)
    for v in fits.values():
        assert np.array_equal(v[:,XS>=1264],b[:,XS>=1264])
        assert np.array_equal(v[YS<=263],b[YS<=263])
        assert np.array_equal(v[:,XS<=1255],b[:,XS<=1255])
    with open(out,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("frame","sigma","y","skin_relative","longitudinal_step","left_of_shadow_cross_step"))
        for k,img in {"ref":r,"992":b,**fits}.items():
            for s in (*scales,.65,1.65):
                for i,yr in enumerate(ROWS):
                    w.writerow((k,s,yr,*np.round(metrics(img,s)[:,i],3)))
if __name__=="__main__":
    run(*sys.argv[1:])
