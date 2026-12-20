"""Numerical preflight: ten screened slope fields and zero-valued boundary joins."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, laplace
from scipy.sparse import diags, eye, kronsum
from scipy.sparse.linalg import spsolve
from lote_planos_1015 import lum, registered
from verificar_corredores_pos1037 import BOXES, GUARDS, rectangle

# Direction across, not along, the target relief.
CROSS_AXIS = {k:int(k not in ("A1","B4")) for k in BOXES}

def solve_field(guide, penalty=0.15):
    """Fit ref–base curvature inside a fixed rim, not reference pixel values."""
    h,w=np.subtract(guide.shape,4)
    def second(n):
        return diags([1,-2,1],[-1,0,1],shape=(n,n),dtype=float,format="csr")
    mat=kronsum(-second(w),-second(h),format="csr")+penalty*eye(h*w)
    drive=-laplace(guide,mode="nearest")[2:-2,2:-2]
    correction=np.zeros_like(guide)
    correction[2:-2,2:-2]=spsolve(mat,drive.ravel()).reshape(h,w)
    return correction

def preflight(ref, base):
    cover=np.zeros(base.shape,dtype=np.uint8)
    for name,(x0,y0,x1,y1) in BOXES.items():
        area=rectangle(BOXES[name])
        assert not any((area&m).any() for m in GUARDS.values()), name
        cover+=area
        cut=np.s_[y0-175:y1-174,x0-876:x1-875]
        r=gaussian_filter(ref[cut],.8)
        b=gaussian_filter(base[cut],.8)
        a=CROSS_AXIS[name]
        # Fit only curvature; cap guides so the original's texture is not transferred.
        field=solve_field(gaussian_filter(r-b,.65))
        unscaled=field.copy()
        p90=float(np.quantile(np.abs(np.diff(r,axis=1-a)),.90))
        # Near the ends a narrow strip must not create a new steep longitudinal join.
        steps=np.abs(np.diff(field,axis=1-a))
        end=np.take(steps,[1,2,-3,-2],axis=1-a)
        if end.max()>p90:
            field*=p90/end.max()
        # The outer two rows and columns are unmodified; no post-fit clipping.
        assert np.all(field[:2]==0) and np.all(field[-2:]==0)
        assert np.all(field[:,:2]==0) and np.all(field[:,-2:]==0)
        before=np.diff(b,axis=a)-np.diff(r,axis=a)
        after=np.diff(b+field,axis=a)-np.diff(r,axis=a)
        core=(slice(2,-2),slice(2,-2))
        def rms(v):return np.sqrt(np.square(v[core]).mean())
        yield (name,p90,np.max(end),np.abs(unscaled).max(),np.abs(field).max(),
               int((np.abs(field)>=1).sum()),rms(before),rms(after)),field
    assert cover.max()==1

def main(original,retained,out):
    base=np.asarray(Image.open(retained).convert("RGB"),float)
    assert base.shape==(259,434,3)
    # A flat relative plane has zero Laplacian; the bounded solver must leave it alone.
    h,w=np.indices((12,17),dtype=float)
    assert np.max(np.abs(solve_field(1.25*h-.75*w+14)))<1e-10
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("id","ref_longitudinal_p90","uncapped_end_step","uncapped_peak",
                         "capped_peak","samples_abs_ge1","core_derivative_rms_before","core_derivative_rms_after"))
        for row,_ in preflight(lum(registered(original)),lum(base)):
            writer.writerow([round(v,5) if isinstance(v,(float,np.floating)) else v for v in row])

if __name__=="__main__":
    main(*sys.argv[1:])
