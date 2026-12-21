"""Fit A5 and D1 as paired slopes, with separate control for contact/return."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import ease,lum,registered
from campos_reservas_pos1041 import specs as old_specs
from corredores_pos1041 import SCALES

LIMIT={"A5":((1142,1149),(364,373)),"D1":((250,255),(1266,1277))}
FIT=(.82,1.42)

def fit(k,r,b,hold_even=False):
    axis,a,n,target,guard,core=old_specs(k)
    aa,nn=LIMIT[k]; N,A=np.meshgrid(n,a,indexing="ij")
    active=(N>=nn[0])&(N<nn[1])&(A>=aa[0])&(A<aa[1])
    if k=="A5":
        # Darken the plane just above the rise and balance only inside the
        # upper face; anything y>=373 is left byte-identical.
        normals=(365,367,369,371,372)
    else:
        # Positive then negative masses of the same fold, not separate patches.
        normals=(1267,1269,1271,1273,1275)
    shapes=np.stack([ease(1-abs(N-i)/3)*ease(1-abs(A-j)/3.3)*active
                     for i in normals for j in range(*aa,2)])
    train=core&((a%2==1) if hold_even else (a%2==0))
    apex=(n[:-1]>=1267)&(n[:-1]<=1269) if k=="D1" else (n[:-1]>=365)&(n[:-1]<=366)
    am=a[:-1]+.5
    collar=((am>=aa[0]-2)&(am<aa[0]+1.5))|((am>=aa[1]-2.5)&(am<=aa[1]+1))
    def obs(v,s):
        u=gaussian_filter(v,s)
        z=np.diff(u,axis=0); t=np.diff(u,axis=1)
        return z[np.ix_(target,train)], z[np.ix_(guard,core)],z[np.ix_(apex,train)],t[np.ix_(active.any(axis=1),collar)]
    def f(v):
        return np.concatenate([np.r_[p.ravel()*1.8,q.ravel()*.8,b.ravel()*.55,t.ravel()*.8]
                               for p,q,b,t in (obs(v,s) for s in FIT)])
    D=np.column_stack([f(q) for q in shapes]); z=f(lum(b)-r)
    G=np.column_stack([np.concatenate([obs(v,s)[1].ravel() for s in FIT]) for v in shapes])
    prev=np.concatenate([obs(lum(b)-r,s)[1].ravel() for s in FIT])
    margin=np.abs(prev)+.2
    P=shapes[:,active].T
    opt=minimize(lambda v:float(np.mean((D@v+z)**2)+.002*v@v),np.zeros(len(shapes)),
                 jac=lambda v:2*D.T@(D@v+z)/z.size+.004*v,
                 method="SLSQP",bounds=[(-38,38)]*len(shapes),
                 constraints=[LinearConstraint(G,-margin-prev,margin-prev),
                              LinearConstraint(P,-b[active].min(axis=1),255-b[active].max(axis=1))],
                 options={"maxiter":250,"ftol":1e-8})
    assert opt.success,(k,opt.message)
    d=np.tensordot(opt.x,shapes,axes=1)
    assert not d[~active].any()
    return d

def run(original,trial,out):
    r0=registered(original)
    im=np.asarray(Image.open(trial).convert("RGB"),float)
    with open(out,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("profile","sigma","held","measure","trial1041","proposed"))
        for k in LIMIT:
            axis,a,n,target,guard,core=old_specs(k)
            aa,nn=LIMIT[k]
            roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
            r,b=r0[roi],im[roi]
            if axis=="y":
                r,b=r.transpose(1,0,2),b.transpose(1,0,2)
            r=lum(r)
            for even in (False,True):
                d=fit(k,r,b,even); p=np.rint(b+d[:,:,None])
                assert p.min()>=0 and p.max()<=255 and not np.array_equal(b,p)
                held=core&((a%2==0) if even else (a%2==1))
                for s in SCALES:
                    rr,bb,pp=[gaussian_filter(v,s) for v in (r,lum(b),lum(p))]
                    g=[np.diff(v,axis=0) for v in (rr,bb,pp)]
                    for name,m in (("normal_target",target),("normal_neighbor",guard)):
                        vals=[np.mean((v-g[0])[np.ix_(m,held)]**2)**.5 for v in g[1:]]
                        w.writerow((k,s,"even" if even else "odd",name,*np.round(vals,4)))
                    am=a[:-1]+.5
                    collar=((am>=aa[0]-2)&(am<aa[0]+1.5))|((am>=aa[1]-2.5)&(am<=aa[1]+1))
                    gm=[np.diff(v,axis=1) for v in (rr,bb,pp)]
                    vals=[np.mean((v-gm[0])[np.ix_((n>=nn[0])&(n<nn[1]),collar)]**2)**.5 for v in gm[1:]]
                    w.writerow((k,s,"even" if even else "odd","long_join",*np.round(vals,4)))
if __name__=="__main__":
    run(*sys.argv[1:])
