"""Fit distinct 1042 target profiles, leaving study images unmodified."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import lsq_linear
from lote_planos_1015 import ease,lum,registered
from corredores_pos1041 import PLANS,SUPPORT,SCALES

FIT=(.80,1.40)

def specs(k):
    axis,seq,t,c,sg=PLANS[k]; aa,nn=SUPPORT[k]
    a=np.arange(aa[0]-5,aa[1]+6)
    n=np.arange(min(nn[0]-5,int(c[0])-2),max(nn[1]+6,int(c[1])+4))
    m=n[:-1]+.5
    return axis,a,n,(m>=t[0])&(m<=t[1]),(m>=c[0])&(m<=c[1]),np.isin(a,list(seq))

def field(k,r,b,hold_even=False):
    axis,a,n,target,neighbor,core=specs(k)
    aa,nn=SUPPORT[k]
    N,A=np.meshgrid(n,a,indexing="ij")
    active=(N>=nn[0])&(N<nn[1])&(A>=aa[0])&(A<aa[1])
    S=np.stack([ease(1-abs(N-i)/2.8)*ease(1-abs(A-j)/2.8)*active
                for i in range(*nn,2) for j in range(*aa,2)])
    cols=core&((a%2==1) if hold_even else (a%2==0))
    mids=a[:-1]+.5
    long=(mids>=aa[0]-2)&(mids<=aa[1]+1)
    def features(v):
        parts=[]
        for s in FIT:
            u=gaussian_filter(v,s)
            dv=np.diff(u,axis=0); da=np.diff(u,axis=1)
            pen_n,pen_l={"A5":(2.6,1.3),"C1":(.8,2.),"D2":(4.5,.65),"D4":(.8,3.2),"D1":(.8,.85)}.get(k,(.8,.55))
            parts.extend([dv[np.ix_(target,cols)].ravel(),
                          dv[np.ix_(neighbor,core)].ravel()*pen_n,
                          da[np.ix_(active.any(axis=1),long)].ravel()*pen_l])
        return np.concatenate(parts)
    M=np.column_stack([features(v) for v in S])
    z=features(lum(b)-r)
    reg=.35*np.eye(len(S))
    sol=lsq_linear(np.vstack([M,reg]),-np.r_[z,np.zeros(len(S))],bounds=(-37,37),method="bvls",tol=1e-8)
    assert sol.success,k
    q=np.tensordot(sol.x,S,axes=1)
    d=np.minimum(np.maximum(q,-b.min(axis=2)),255-b.max(axis=2))
    assert not d[~active].any()
    return d

def run(original,trial,out):
    reference=registered(original)
    img=np.asarray(Image.open(trial).convert("RGB"),float)
    with open(out,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("profile","sigma","held","measure","trial1041","proposed","pixels"))
        for k in PLANS:
            axis,a,n,target,neighbor,core=specs(k)
            aa,nn=SUPPORT[k]
            roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
            r,b=reference[roi],img[roi]
            if axis=="y":
                r,b=r.transpose(1,0,2),b.transpose(1,0,2)
            r=lum(r)
            for even in (False,True):
                d=field(k,r,b,even); p=np.rint(b+d[:,:,None])
                assert p.min()>=0 and p.max()<=255
                count=int((b!=p).any(axis=2).sum())
                held=core&((a%2==0) if even else (a%2==1))
                for s in SCALES:
                    rr,bb,pp=[gaussian_filter(v,s) for v in (r,lum(b),lum(p))]
                    g=[np.diff(v,axis=0) for v in (rr,bb,pp)]
                    for name,m in (("normal_target",target),("normal_neighbor",neighbor)):
                        vals=[np.mean((v-g[0])[np.ix_(m,held)]**2)**.5 for v in g[1:]]
                        w.writerow((k,s,"even" if even else "odd",name,*np.round(vals,4),count))
                    nz=(n>=nn[0])&(n<nn[1])
                    az=a[:-1]+.5
                    collar=((az>=aa[0]-2)&(az<=aa[0]+1))|((az>=aa[1]-2)&(az<=aa[1]+1))
                    dg=[np.diff(v,axis=1) for v in (rr,bb,pp)]
                    vals=[np.mean((v-dg[0])[np.ix_(nz,collar)]**2)**.5 for v in dg[1:]]
                    w.writerow((k,s,"even" if even else "odd","long_join",*np.round(vals,4),count))
if __name__=="__main__":
    run(*sys.argv[1:])
