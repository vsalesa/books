"""Numerical profile proposals for 1040; never writes a drawing."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import ease, lum, registered

# (axis, along box, normal box, editable along, editable normal, target windows).
# Normal coordinates are edge midpoints for target windows, pixels elsewhere.
PLANS = {
    "B1": ("x",(1146,1166),(305,346),(1153,1159),(312,321),((313.5,315.5),(317.5,319.5))),
    "B2": ("x",(1167,1186),(290,322),(1172,1179),(293,302),((295.5,298.5),)),
    "D2": ("y",(266,287),(1271,1300),(272,280),(1276,1284),((1278.5,1281.5),)),
}

def grad(a,s):
    return np.diff(gaussian_filter(a,s),axis=0)

def fit(ref, base, n, x, edit_n, edit_x, target):
    nn,xx=np.meshgrid(n,x,indexing="ij")
    active=(nn>=edit_n[0])&(nn<edit_n[1])&(xx>=edit_x[0])&(xx<edit_x[1])
    longitudinal=active.any(axis=0)
    train=longitudinal&(x%2==0)
    shapes=np.stack([ease(1-abs(nn-i)/3)*ease(1-abs(xx-j)/3)*active
                     for i in range(*edit_n,2) for j in range(*edit_x,2)])
    def features(v):
        return np.concatenate([grad(v,s)[np.ix_(target,train)].ravel() for s in (.8,1.4)])
    design=np.column_stack([features(v) for v in shapes])
    offset=features(base-ref)
    A=np.stack([np.diff(v,axis=1).ravel() for v in shapes],axis=1)
    A=A[np.any(A,axis=1)]
    cap=float(np.quantile(np.abs(np.diff(gaussian_filter(ref,.8),axis=1)),.9))
    def loss(a):
        e=design@a+offset
        return float(np.mean(e**2)+.002*(a@a))
    def jac(a):
        return 2*design.T@(design@a+offset)/offset.size+.004*a
    result=minimize(loss,np.zeros(len(shapes)),jac=jac,method="SLSQP",
                    bounds=[(-28,28)]*len(shapes),constraints=[LinearConstraint(A,-cap,cap)],
                    options={"maxiter":200,"ftol":1e-8})
    assert result.success, result.message
    field=np.tensordot(result.x,shapes,axes=1)
    assert not field[~active].any()
    assert np.abs(np.diff(field,axis=1)).max() <= cap+1e-6
    return field,longitudinal

def run(original,retained,report):
    ref=lum(registered(original))
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)
    assert ref.shape==rgb.shape[:2]
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","sigma","window","section","rmse_base","rmse_model","field_pixels"))
        for key,(axis,x_range,n_range,edit_x,edit_n,windows) in PLANS.items():
            n,x=np.arange(*n_range),np.arange(*x_range)
            section=np.ix_(n-175,x-876) if axis=="x" else np.ix_(x-175,n-876)
            r,b=ref[section],rgb[section]
            if axis=="y":
                r,b=r.T,b.transpose(1,0,2)
            center=n[:-1]+.5
            masks=[(center>=lower)&(center<=upper) for lower,upper in windows]
            target=np.logical_or.reduce(masks)
            field,active=fit(r,lum(b),n,x,edit_n,edit_x,target)
            updated=b+field[:,:,None]
            assert updated.min()>=0 and updated.max()<=255
            rounded=np.rint(updated)
            count=np.count_nonzero(np.any(b!=rounded,axis=2))
            assert count, key
            for s in (.65,1.15,1.65):
                rr,bb,pp=[grad(z,s) for z in (r,lum(b),lum(rounded))]
                for label,mask in zip([str(z) for z in windows]+["other"],masks+[~target]):
                    for where,xx in (("held",active&(x%2==1)),("joins",~active)):
                        scores=[np.mean((g-rr)[np.ix_(mask,xx)]**2)**.5 for g in (bb,pp)]
                        w.writerow((key,s,label,where,*np.round(scores,4),count))

if __name__=="__main__":
    run(*sys.argv[1:])
