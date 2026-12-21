"""Remove local face-tone artifacts without shifting the normal edge."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import lsq_linear
from lote_planos_1015 import ease,lum,registered
from caras_tono_pos1041 import PLANS,SCALES

PROFILES={
    "A1_skin":((1034,1041,302,307),(1037,303,304),"y",(298,301)),
    "A4_skin":((1122,1127,343,350),(1122,346,347),"x",(1117,1121)),
}
TRAIN=(.7,1.35)

def find_boxes(x,y,box):
    a,b,c,d=box
    return np.ix_((y>=c)&(y<d),(x>=a)&(x<b))
def fit(k,r,b,x,y):
    mask,_,axis,ridge=PROFILES[k]
    _,target,anchors=PLANS[k]
    xx,yy=np.meshgrid(x,y)
    active=(xx>=mask[0])&(xx<mask[1])&(yy>=mask[2])&(yy<mask[3])
    shapes=np.stack([ease(1-abs(xx-c)/2.75)*ease(1-abs(yy-d)/2.5)*active
                     for c in range(mask[0],mask[1],2) for d in range(mask[2],mask[3],2)])
    reg=find_boxes(x,y,target)
    side=[find_boxes(x,y,box) for box in anchors]
    def features(v):
        rows=[]
        for s in TRAIN:
            z=gaussian_filter(v,s)
            normal=np.diff(z,axis=0 if axis=="y" else 1)
            i=y[:-1]+.5 if axis=="y" else x[:-1]+.5
            part=(i>=ridge[0])&(i<=ridge[1])
            keep=normal[part,:] if axis=="y" else normal[:,part]
            tissue=z[reg].mean()-np.concatenate([z[p].ravel() for p in side]).mean()
            # Preserve the measured ridge gradient; keep collar motion small.
            dy=np.diff(z,axis=0); dx=np.diff(z,axis=1)
            if k=="A1_skin":
                collateral=dx[np.ix_((y>=302)&(y<=305),(x[:-1]>=1037)&(x[:-1]<=1039))].ravel()*1.7
            else:
                collateral=normal[np.ix_((y>=344)&(y<=348),part)].ravel()*1.1
            rows.append(np.r_[tissue*6,keep.ravel()*.95,dy.ravel()*.27,dx.ravel()*.27,collateral])
        return np.concatenate(rows)
    A=np.column_stack([features(v) for v in shapes]); regn=.25*np.eye(len(shapes))
    offset=features(lum(b)-r)
    sol=lsq_linear(np.vstack([A,regn]),-np.r_[offset,np.zeros(len(shapes))],bounds=(-55,30),method="bvls",tol=1e-8)
    assert sol.success
    v=np.tensordot(sol.x,shapes,axes=1)
    assert not v[~active].any()
    assert (b+v[:,:,None]).min()>=0 and (b+v[:,:,None]).max()<=255
    return v

def run(original,trial,report):
    ref=registered(original)
    img=np.asarray(Image.open(trial).convert("RGB"),float)
    with open(report,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("profile","sigma","measure","reference","1041","proposed"))
        for k,(active,probe,axis,ridge) in PROFILES.items():
            (x0,x1,y0,y1),target,anchors=PLANS[k]
            x,y=np.arange(x0,x1),np.arange(y0,y1)
            ix=np.ix_(y-175,x-876)
            r,b=lum(ref[ix]),img[ix]
            p=np.rint(b+fit(k,r,b,x,y)[:,:,None])
            if k=="A4_skin":
                assert np.array_equal(b[y>=350],p[y>=350])
            for s in SCALES:
                vv=[gaussian_filter(im,s) for im in (r,lum(b),lum(p))]
                def tone(z):
                    inside=z[find_boxes(x,y,target)].ravel()
                    side=np.concatenate([z[find_boxes(x,y,box)].ravel() for box in anchors])
                    return np.median(inside)-np.median(side)
                w.writerow((k,s,"relative_luma",*[round(tone(z),4) for z in vv]))
                i,j,j1=probe
                t=[v[j-y0,i-x0]-v[j1-y0,i-x0] for v in vv]
                w.writerow((k,s,"local_gradient",*np.round(t,4)))
                if k=="A1_skin":
                    protected=[v[303-y0,1039-x0]-v[303-y0,1038-x0] for v in vv]
                else:
                    protected=[v[350-y0,1117-x0]-v[349-y0,1117-x0] for v in vv]
                w.writerow((k,s,"seam_guard",*np.round(protected,4)))
                g=[np.diff(v,axis=0 if axis=="y" else 1) for v in vv]
                n=y[:-1]+.5 if axis=="y" else x[:-1]+.5
                q=(n>=ridge[0]-1)&(n<=ridge[1]+1)
                for a in ((1035,1036,1037,1038) if k=="A1_skin" else (344,345,346,347,348)):
                    vals=[v[q,a-x0] if axis=="y" else v[a-y0,q] for v in g]
                    pk=[n[q][np.argmax(v)] for v in vals]
                    w.writerow((k,s,f"ridge_at_{a}",*pk))
if __name__=="__main__":
    run(*sys.argv[1:])
