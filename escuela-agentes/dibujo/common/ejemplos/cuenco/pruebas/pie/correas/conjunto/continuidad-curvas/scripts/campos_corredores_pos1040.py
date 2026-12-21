"""Fit six distinct 1041 supports against retained 992, without rendering."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import ease,lum,registered
from corredores_pos1040 import PLANS,SCALES

# End-exclusive along/normal edit support. The neighboring reference bands
# are in PLANS and are not free to move merely to improve the average.
SUPPORT={
    "A2":((1113,1119),(302,310)),
    "B1":((1159,1165),(320,328)),
    "B2":((1180,1186),(304,311)),
    "C3":((218,222),(1247,1254)),
    "D2":((281,285),(1276,1287)),
    "D5":((273,276),(1254,1261)),
}
TRAIN=(.8,1.4)

def specs(k):
    axis,seq,t,c,sign=PLANS[k]
    aa,nn=SUPPORT[k]
    a=np.arange(aa[0]-5,aa[1]+6)
    n=np.arange(min(nn[0]-5,int(c[0])-2),max(nn[1]+6,int(c[1])+4))
    m=n[:-1]+.5
    target=(m>=t[0])&(m<=t[1])
    guard=(m>=c[0])&(m<=c[1])
    core=np.isin(a,list(seq))
    edit=(a>=aa[0])&(a<aa[1])
    return axis,a,n,target,guard,core,edit,nn

def from_rgb(ref,b,k,*,held_even=False):
    axis,a,n,target,guard,core,edit,nn=specs(k)
    az,nz=np.meshgrid(a,n)
    mask=edit[None,:]&(nz>=nn[0])&(nz<nn[1])
    shapes=np.stack([ease(1-abs(nz-i)/2.8)*ease(1-abs(az-j)/2.8)*mask
                     for i in range(*nn,2) for j in a[edit][::2]])
    base=lum(b)
    train=core&((a%2==1) if held_even else (a%2==0))
    collar=~edit & (a>=a[edit][0]-2)&(a<=a[edit][-1]+2)
    def obs(v,s):
        f=gaussian_filter(v,s)
        g=np.diff(f,axis=0)
        return g[np.ix_(target,train)].ravel(),g[np.ix_(guard,core|collar)].ravel(),np.diff(f,axis=1)
    def features(v):
        rows=[]
        for s in TRAIN:
            ta,co,along=obs(v,s)
            # Fit the main normal slope, with a separate penalty for neighboring
            # material and longitudinal alignment at both edit collars.
            q=along[np.ix_(mask.any(axis=1),collar[:-1]|collar[1:])]
            rows.append(np.r_[ta,.75*co,.85*q.ravel()])
        return np.concatenate(rows)
    D=np.column_stack([features(v) for v in shapes])
    offset=features(base-ref)
    A=np.stack([np.diff(v,axis=1).ravel() for v in shapes],axis=1)
    A=A[np.any(A,axis=1)]
    cap=max(1.,float(np.quantile(np.abs(np.diff(gaussian_filter(ref,.8),axis=1)),.90)))
    px=shapes[:,mask].T
    G=np.column_stack([np.concatenate([obs(v,s)[1] for s in TRAIN]) for v in shapes])
    old=np.concatenate([obs(base-ref,s)[1] for s in TRAIN])
    limit=np.abs(old)+.35
    result=minimize(lambda a:float(np.mean((D@a+offset)**2)+.002*a@a),np.zeros(len(shapes)),
                    jac=lambda a:2*D.T@(D@a+offset)/offset.size+.004*a,
                    method="SLSQP",bounds=[(-38,38)]*len(shapes),
                    constraints=[LinearConstraint(A,-cap,cap),
                                 LinearConstraint(G,-limit-old,limit-old),
                                 LinearConstraint(px,-b[mask].min(axis=1),255-b[mask].max(axis=1))],
                    options={"maxiter":220,"ftol":1e-8})
    assert result.success,(k,result.message)
    d=np.tensordot(result.x,shapes,axes=1)
    assert not d[~mask].any()
    assert np.abs(np.diff(d,axis=1)).max()<=cap+1e-6
    return d

def run(original,retained,trial,out):
    reference=registered(original)
    keep=np.asarray(Image.open(retained).convert("RGB"),float)
    prev=np.asarray(Image.open(trial).convert("RGB"),float)
    with open(out,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("id","sigma","eval","metric","ref","anchor","comparison","proposed","changed_pixels"))
        for k in PLANS:
            axis,a,n,target,guard,core,edit,_=specs(k)
            roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
            r,b,t=[im[roi] for im in (reference,keep,prev)]
            if axis=="y":
                r,b,t=[im.transpose(1,0,2) for im in (r,b,t)]
            r=lum(r)
            # The eventual candidate uses the even fit. The odd fit gives a
            # complementary independent check without creating image variants.
            for held_even in (False,True):
                d=from_rgb(r,b,k,held_even=held_even)
                u=b+d[:,:,None]
                assert u.min()>=-1e-6 and u.max()<=255+1e-6,k
                p=np.rint(u)
                count=int((p!=b).any(axis=2).sum())
                held=core&((a%2==0) if held_even else (a%2==1))
                for s in SCALES:
                    views=[gaussian_filter(z,s) for z in (r,lum(b),lum(t),lum(p))]
                    g=[np.diff(z,axis=0) for z in views]
                    for label,m,h in (("normal_target",target,held),("normal_neighbor",guard,held),
                                      ("normal_join",target,~edit)):
                        err=[np.mean((q-g[0])[np.ix_(m,h)]**2)**.5 for q in g]
                        w.writerow((k,s,"even" if held_even else "odd",label,*np.round(err,4),count))
                    j=[np.diff(z,axis=1) for z in views]
                    collar=(a[:-1]>=a[edit][0]-2)&(a[:-1]<=a[edit][-1]+1)&~(edit[:-1]&edit[1:])
                    use=np.logical_or(np.r_[target,False],np.r_[False,target])
                    err=[np.mean((q-j[0])[np.ix_(use,collar)]**2)**.5 for q in j]
                    w.writerow((k,s,"even" if held_even else "odd","long_join",*np.round(err,4),count))
if __name__=="__main__":
    run(*sys.argv[1:])
